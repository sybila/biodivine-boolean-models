import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from check_ginsim import audit, compare_sbml, load_model


ROOT = Path(__file__).resolve().parents[1]

# Expected results for every Boolean GINML file with inactive declared edges.
# Files not listed here are expected to have no inactive edges.  Keeping the
# complete list makes the repository-wide audit a regression test, rather than
# just a check of the four examples from the original prototype.
EXPECTED_INACTIVE = {
    "sources/023_MAMMALIAN-CELL-CYCLE-2006/source.ginsim.zginml": {
        ("CycA", "CycE"),
        ("CycE", "CycE"),
        ("cdh1", "Cdc20"),
        ("p27", "CycE"),
    },
    "sources/026_BUDDING-YEAST-CELL-CYCLE-2009/source.ginsim.zginml": {
        ("CKI", "Clb5"),
        ("SMBF", "CKI"),
    },
    "sources/027_WG-PATHWAY-OF-DROSOPHILA/source.ginsim.zginml": {
        ("Dally", "Wg"),
        ("Dlp", "Wg"),
    },
    "sources/032_T-CELL-SIGNALLING-2006/source.ginsim.zginml": {
        ("Fyn", "PAGCsk"),
    },
    "sources/080_TCR-SIGNALING-2018/source.ginsim.zginml": {
        ("AP1", "AP1"),
        ("CBLB", "PIK3R1"),
        ("CCBLp", "ZAP70"),
        ("CD28", "LCK"),
        ("CD28p", "ZAP70"),
        ("CD6p", "VAV1"),
        ("CSK", "LCKr"),
        ("DGKZ", "DAG"),
        ("DUSP", "ERK"),
        ("GSK3b", "CREB1"),
        ("GSK3b", "NFAT"),
        ("NFkB", "NFKBIA"),
        ("NFkB", "NFkB"),
        ("PTPN22", "LCK"),
        ("PTPN22", "VAV1"),
        ("PTPN22", "ZAP70"),
        ("PTPN6", "LCK"),
    },
    "sources/081_TLR5-SIGNALING-2018/source.raw.zginml": {
        ("AP1", "AP1"),
        ("Akt", "MAP2K3"),
        ("CREB1", "PICytokines"),
        ("DUSP", "ERK"),
        ("DUSP", "JNK"),
        ("DUSP", "P38a"),
        ("NFkB", "NFKBIA"),
        ("NFkB", "NFkB"),
        ("TNFAIP3", "IKBKB"),
    },
    "sources/082_TCR-TLR5-SIGNALING-2018/source.ginsim.zginml": {
        ("AP1", "AP1"),
        ("Akt", "MAP2K3"),
        ("CCBLp", "ZAP70"),
        ("CD28", "LCK"),
        ("CD28p", "ZAP70"),
        ("CD6p", "VAV1"),
        ("CREB1", "PICytokines"),
        ("CSK", "LCKr"),
        ("DGKZ", "DAG"),
        ("DUSP", "ERK"),
        ("GSK3b", "CREB1"),
        ("GSK3b", "NFAT"),
        ("NFkB", "NFKBIA"),
        ("NFkB", "NFkB"),
        ("PTPN22", "LCK"),
        ("PTPN22", "VAV1"),
        ("PTPN22", "ZAP70"),
        ("PTPN6", "LCK"),
    },
    "sources/083_SIGNALING-IN-PROSTATE-CANCER/source.raw.zginml": {
        ("AR_ERG", "EMT"),
        ("ATM", "E2F1"),
        ("ATR", "E2F1"),
        ("BMP2", "SHH"),
        ("Carcinogen", "p53"),
        ("Caspase3", "BAD"),
        ("EGFR", "EGFR"),
        ("EP300", "BRCA1"),
        ("ERK", "EGFR"),
        ("ETS1", "BCL2"),
        ("EZH2", "Invasion"),
        ("FGFR3", "PTEN"),
        ("FGFR3", "RAS"),
        ("FOXA1", "E2F1"),
        ("GLI", "WNT"),
        ("HIF1", "TGFBR"),
        ("MEK1_2", "IDH1"),
        ("NKX3_1", "AR_ERG"),
        ("PDK1", "AKT"),
        ("PKC", "EGFR"),
        ("PTEN", "PIP3"),
        ("ROS", "DNA_Damage"),
        ("RUNX2", "FGFR3"),
        ("Rheb", "mTORC1"),
        ("SHH", "AKT"),
        ("Slug", "RUNX2"),
        ("TGFBR", "RAS"),
        ("beta_catenin", "EMT"),
    },
    "sources/086_TUMOUR-CELL-INVASION-AND-MIGRATION-REDUCED/source.raw.zginml": {
        ("GF", "AKT2"),
        ("Notch_pthw", "AKT2"),
        ("TGFb_pthw", "AKT2"),
        ("miRNA", "p53"),
        ("miRNA", "p63_73"),
    },
    "sources/090_MAPK-REDUCED-2/source.raw.zginml": {
        ("RAS", "PI3K"),
    },
    "sources/091_MAPK-REDUCED-3/source.raw.zginml": {
        ("RAS", "PI3K"),
    },
    "sources/096_ERBB-REGULATED-G1-S-TRANSITION/source.raw.zginml": {
        ("CDK2", "pRB1"),
        ("ERalpha", "p21"),
        ("ERalpha", "p27"),
    },
    "sources/097_DROSOPHILA-WINGS-AP/source.raw.zginml": {
        ("N", "Ser"),
        ("N2", "Ser2"),
    },
    "sources/108_GEROCONVERSION/source.ginsim.zginml": {
        ("Therapy", "mTORC1_S6K1"),
    },
    "sources/287_TOLEROGENIC-DENDRITIC-CELLS/source.raw.zginml": {
        ("CEBPB", "CCL18"),
        ("GAL4", "CCR7"),
        ("TCF7L2", "CCL18"),
        ("TCF7L2", "CCR7"),
        ("TCF7L2", "IL10_gene"),
        ("TFCP2L1", "IL10_gene"),
    },
}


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

    def test_all_boolean_models_and_notes(self):
        paths = sorted([*(ROOT / "sources").glob("*/*.ginml"), *(ROOT / "sources").glob("*/*.zginml")])
        boolean_files = 0
        seen = set()
        for path in paths:
            relative = path.relative_to(ROOT).as_posix()
            try:
                model = load_model(path)
            except ValueError as error:
                if "multivalued GINML" in str(error):
                    continue
                raise
            boolean_files += 1
            seen.add(relative)
            with self.subTest(model=relative):
                inactive = audit(*model)
                self.assertEqual(inactive, EXPECTED_INACTIVE.get(relative, set()))
                notes = (path.parent / "notes.md").read_text()
                for source, target in inactive:
                    self.assertIn(f"`{source} -> {target}`", notes)
        self.assertEqual(boolean_files, 42)
        self.assertEqual(set(EXPECTED_INACTIVE) - seen, set())

    def test_rule_less_input_with_incoming_edges(self):
        source = ROOT / "sources" / "027_WG-PATHWAY-OF-DROSOPHILA"
        model = load_model(source / "source.ginsim.zginml")
        self.assertEqual(audit(*model), {("Dally", "Wg"), ("Dlp", "Wg")})
        self.assertNotIn("Wg", compare_sbml(source / "source.sbml", *model))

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
