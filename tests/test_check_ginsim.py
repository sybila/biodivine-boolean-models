import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from check_ginsim import audit, compare_sbml, load_model


ROOT = Path(__file__).resolve().parents[1]


class GinsimAuditTests(unittest.TestCase):
    def test_published_boolean_models(self):
        cases = [
            ("026", 60, {("CKI", "Clb5"), ("SMBF", "CKI")}),
            ("029", 11, set()),
            ("097", 16, {("N", "Ser"), ("N2", "Ser2")}),
            ("104", 42, set()),
        ]
        for model_id, edge_count, inactive in cases:
            with self.subTest(model=model_id):
                source = next((ROOT / "sources").glob(f"{model_id}_*"))
                model = load_model(next(source.glob("*.zginml")))
                self.assertEqual(sum(map(len, model[2].values())), edge_count)
                self.assertEqual(audit(*model), inactive)
                self.assertEqual(compare_sbml(source / "source.sbml", *model), [])

    def test_cli_reports_export_differences(self):
        source = ROOT / "sources" / "031_CELL-CYCLE-TRANSCRIPTION"
        result = subprocess.run(
            [sys.executable, str(ROOT / "check_ginsim.py"), str(source / "source.ginsim.zginml"),
             "--sbml", str(source / "source.sbml")],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("SBML update rules differ for: CLN3, SBF", result.stderr)

    def test_model_097_witnesses(self):
        path = ROOT / "sources" / "097_DROSOPHILA-WINGS-AP" / "source.raw.zginml"
        output = io.StringIO()
        with redirect_stdout(output):
            audit(*load_model(path), witnesses=True)
        witnesses = output.getvalue().splitlines()
        self.assertEqual(len(witnesses), 14)
        self.assertIn("N -> Dl: 0 -> 1; Ap=0", witnesses)
        self.assertTrue(all(not line.startswith("N -> Ser:") for line in witnesses))

    def test_wide_plain_ginml_rule(self):
        # A shared output with 80 regulators is too wide for a truth table.
        nodes = "".join(f'<node id="x{i}" input="true"/>' for i in range(80))
        edges = "".join(f'<edge id="edge{i}" from="x{i}" to="Y"/>' for i in range(80))
        expression = " | ".join(["x0:1", *(f"(x0#1 &amp; x{i})" for i in range(1, 80))])
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "wide.ginml"
            path.write_text(
                '<gxl><graph class="regulatory">' + nodes
                + f'<node id="Y"><value val="1"><exp str="{expression}"/></value></node>'
                + edges + '</graph></gxl>'
            )
            self.assertEqual(audit(*load_model(path)), {(f"x{i}", "Y") for i in range(1, 80)})

    def test_rejects_unknown_operands_and_multivalued_nodes(self):
        cases = [
            ('<node id="A" maxvalue="2"/>', "multivalued"),
            ('<node id="A"><value val="1"><exp str="B"/></value></node>', "unknown expression operand"),
        ]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "unsupported.ginml"
            for node, message in cases:
                with self.subTest(case=message):
                    path.write_text(f'<gxl><graph class="regulatory">{node}</graph></gxl>')
                    with self.assertRaisesRegex(ValueError, message):
                        load_model(path)
