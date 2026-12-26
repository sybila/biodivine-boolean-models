import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from check_ginsim import audit, audit_booleanized_exports, compare_sbml, load_model, read_graph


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

# The multivalued sources are audited against both Boolean exports.  The union
# includes regulations removed by the later source.sbml input normalization as
# well as those already absent from source.booleanized.sbml.
EXPECTED_MULTIVALUED_INACTIVE = {
    "sources/085_REPROGRAMMING-TESTES-DERIVED-STEM-CELLS/source.raw.zginml": {
        ("IGF1", "PI3K"),
        ("PRDM14", "ETV5"),
        ("Retinol", "PI3K"),
        ("bFGF", "PI3K"),
    },
    "sources/146_BUDDING-YEAST-FAURE-2009/source.ginsim.zginml": {
        ("Cln3", "BUD"),
    },
    "sources/157_CONTROL-OF-TH-DIFFERENTATION/source.ginsim.zginml": {
        ("IL10R", "STAT3"),
    },
    "sources/159_BUDDING-YEAST-CORE/source.ginsim.zginml": {
        ("Cln3", "BUD"),
    },
    "sources/161_DIFFERENTIATION-OF-MONOCYTES/source.ginsim.zginml": {
        ("AKT", "MEK1"),
        ("AP1", "AP1"),
        ("CEBPa", "CEBPa"),
        ("CEBPb", "CEBPb"),
        ("DUSP6", "ERK"),
        ("ERK", "MEK1"),
        ("JAK2", "CSF2R"),
        ("SOCS", "STAT3"),
        ("STAT6", "NFKB1_RelA"),
    },
    "sources/168_DROSOPHILA-NOTCH-PATHWAY/source.ginsim.zginml": {
        ("Bx42", "E_Spl"),
        ("Su_H", "E_Spl"),
        ("p300", "E_Spl"),
    },
    "sources/169_DROSOPHILA-GAP-A/source.ginsim.zginml": {
        ("Gt", "Kni"),
        ("Hb", "Gt"),
        ("Hb", "Kni"),
        ("Kr", "Hb"),
    },
    "sources/170_DROSOPHILA-GAP-B/source.ginsim.zginml": {
        ("Gt", "Kni"),
        ("Hb", "Gt"),
        ("Hb", "Kni"),
        ("Kr", "Hb"),
    },
    "sources/171_DROSOPHILA-GAP-C/source.ginsim.zginml": {
        ("Hb", "Gt"),
        ("Kr", "Hb"),
    },
    "sources/172_DROSOPHILA-GAP-D/source.ginsim.zginml": {
        ("Gt", "Kr"),
        ("Hb", "Kr"),
        ("Kni", "Kr"),
        ("Kr", "Hb"),
    },
    "sources/182_BOOLEAN-CELL-CYCLE/source.ginsim.zginml": {
        ("p27_1", "E2F"),
    },
    "sources/190_BRAF-TREATMENT-RESPONSE/source.ginsim.zginml": {
        ("ERBB2", "ERBB3"),
    },
    "sources/191_SEGMENT-POLARITY-1-CELL/source.ginsim.zginml": {
        ("En", "En"),
        ("Nkd", "En"),
    },
    "sources/192_SEGMENT-POLARITY-6-CELL/source.ginsim.zginml": {
        ("En1", "En1"),
        ("En2", "En2"),
        ("En3", "En3"),
        ("En4", "En4"),
        ("En5", "En5"),
        ("En6", "En6"),
        ("Nkd1", "En1"),
        ("Nkd2", "En2"),
        ("Nkd3", "En3"),
        ("Nkd4", "En4"),
        ("Nkd5", "En5"),
        ("Nkd6", "En6"),
    },
    "sources/194_VULVAR-PRECURSOR-CELLS/source.ginsim.ginml": {
        ("AAPX1", "AAPX1"),
        ("ADSL1", "ADSL1"),
        ("ALAG2", "ALAG2"),
        ("GAP1", "LET60"),
    },
    "sources/195_CTLA4-PD1-CHECKPOINT-INHIBITORS/source.ginsim.zginml": {
        ("ABL1", "ABL1"),
        ("ABL1", "LAT"),
        ("ABL1", "PLCG1_binding"),
        ("ABL1", "ZAP70"),
        ("CAMK2G", "CARD11"),
        ("CBL", "LCK_activity"),
        ("CREBBP", "FOS"),
        ("CSK", "FYN"),
        ("CTLA4", "AKT1"),
        ("DGKA", "DAG"),
        ("FYN", "LCK_activity"),
        ("FYN", "PAG1"),
        ("GAB2", "PTPN11"),
        ("GRAP", "LAT"),
        ("INF2", "LCK"),
        ("LAT", "INPP5D"),
        ("LIME1", "FYN"),
        ("MAP4K1", "LCP2"),
        ("MAP4K1", "MAPK1"),
        ("PDCD1", "BCL2L1"),
        ("PDCD1", "Th2"),
        ("PIP2", "ABL1"),
        ("PTPN22", "FYN"),
        ("f_AKAP5", "Calcineurin"),
        ("f_ROS", "DUSP1"),
        ("f_ROS", "DUSP5"),
        ("f_UNC119", "FYN"),
        ("pY394LCK", "pY394LCK"),
    },
    "sources/197_ANTERIOR-POSTERIOR-BOUNDARY/source.ginsim.zginml": {
        ("CiA_4", "En_4"),
    },
    "sources/198_PAIR-RULE-MODULE/source.ginsim.zginml": {
        ("Eve", "Prd"),
        ("Ftz", "Odd"),
        ("Ftz", "Prd"),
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

    def test_all_ginsim_models_and_notes(self):
        paths = sorted([*(ROOT / "sources").glob("*/*.ginml"), *(ROOT / "sources").glob("*/*.zginml")])
        boolean_files = 0
        multivalued_files = 0
        seen = set()
        for path in paths:
            relative = path.relative_to(ROOT).as_posix()
            graph = read_graph(path)
            multivalued = any(node.get("maxvalue", "1") != "1" for node in graph.findall("node"))
            if multivalued:
                multivalued_files += 1
                inactive = audit_booleanized_exports(path)
                expected = EXPECTED_MULTIVALUED_INACTIVE.get(relative, set())
            else:
                boolean_files += 1
                inactive = audit(*load_model(path))
                expected = EXPECTED_INACTIVE.get(relative, set())
            seen.add(relative)
            with self.subTest(model=relative):
                self.assertEqual(inactive, expected)
                notes = (path.parent / "notes.md").read_text()
                for source, target in inactive:
                    self.assertIn(f"`{source} -> {target}`", notes)
        self.assertEqual(boolean_files, 42)
        self.assertEqual(multivalued_files, 52)
        expected_paths = set(EXPECTED_INACTIVE) | set(EXPECTED_MULTIVALUED_INACTIVE)
        self.assertEqual(expected_paths - seen, set())

    def test_confirmed_multivalued_examples(self):
        cases = {
            "085": {
                ("IGF1", "PI3K"),
                ("PRDM14", "ETV5"),
                ("Retinol", "PI3K"),
                ("bFGF", "PI3K"),
            },
            "157": {("IL10R", "STAT3")},
            "182": {("p27_1", "E2F")},
        }
        for model_id, expected in cases.items():
            with self.subTest(model=model_id):
                source = next((ROOT / "sources").glob(f"{model_id}_*"))
                path = next(iter([*source.glob("*.ginml"), *source.glob("*.zginml")]))
                self.assertEqual(audit_booleanized_exports(path), expected)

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
