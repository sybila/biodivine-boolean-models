import io
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from contextlib import redirect_stdout
from pathlib import Path

from check_ginsim import audit, audit_multivalued, compare_sbml, load_model, read_graph


ROOT = Path(__file__).resolve().parents[1]


def conflict_signature(conflicts):
    return {
        (
            conflict.target,
            ", ".join(f"{name}={value}" for name, value in conflict.levels.items()),
            conflict.mask,
            ", ".join(str(value) for value in conflict.outputs),
        )
        for conflict in conflicts
    }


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

# Expected inactive interactions from exhaustive evaluation of the original
# multivalued GINML rules.  Edge IDs distinguish level-specific interactions.
EXPECTED_MULTIVALUED_INACTIVE = {
    "sources/085_REPROGRAMMING-TESTES-DERIVED-STEM-CELLS/source.raw.zginml": {
        ("IGF1", "PI3K", "IGF1:PI3K"),
        ("PRDM14", "ETV5", "PRDM14:ETV5"),
        ("Retinol", "PI3K", "Retinol:PI3K"),
        ("bFGF", "PI3K", "bFGF:PI3K"),
    },
    "sources/146_BUDDING-YEAST-FAURE-2009/source.ginsim.zginml": {
        ("Cln3", "BUD", "Cln3:BUD"),
    },
    "sources/151_TCR-REDOX-METABOLISM/source.ginsim.zginml": {
        ("cGSH_GSSG", "cGR", "cGSH_GSSG:cGR:1"),
        ("cTRX", "cTR", "cTRX:cTR:1"),
        ("mGSH_GSSG", "mGR", "mGSH_GSSG:mGR:1"),
        ("mTRX", "mTR", "mTRX:mTR:1"),
    },
    "sources/157_CONTROL-OF-TH-DIFFERENTATION/source.ginsim.zginml": {
        ("IL10R", "STAT3", "IL10R:STAT3"),
    },
    "sources/158_LAMBDA-PHAGE-LYSOGENY/source.ginsim.zginml": {
        ("CI", "CI", "CI_CI_0"),
    },
    "sources/159_BUDDING-YEAST-CORE/source.ginsim.zginml": {
        ("Cln3", "BUD", "Cln3:BUD"),
    },
    "sources/161_DIFFERENTIATION-OF-MONOCYTES/source.ginsim.zginml": {
        ("AKT", "MEK1", "AKT:MEK1"),
        ("AP1", "AP1", "AP1:AP1"),
        ("CEBPa", "CEBPa", "CEBPa:CEBPa"),
        ("CEBPb", "CEBPb", "CEBPb:CEBPb"),
        ("DUSP6", "ERK", "DUSP6:ERK"),
        ("ERK", "MEK1", "ERK:MEK1"),
        ("JAK2", "CSF2R", "JAK2:CSF2R"),
        ("SOCS", "STAT3", "SOCS:STAT3"),
        ("STAT6", "NFKB1_RelA", "STAT6:NFKB1_RelA"),
    },
    "sources/168_DROSOPHILA-NOTCH-PATHWAY/source.ginsim.zginml": {
        ("Bx42", "E_Spl", "Bx42:E_Spl"),
        ("Su_H", "E_Spl", "Su_H:E_Spl"),
        ("p300", "E_Spl", "p300:E_Spl"),
    },
    "sources/169_DROSOPHILA-GAP-A/source.ginsim.zginml": {
        ("Gt", "Kni", "Gt:Kni"),
        ("Hb", "Gt", "Hb:Gt"),
        ("Hb", "Kni", "Hb:Kni"),
        ("Kr", "Hb", "Kr:Hb"),
    },
    "sources/170_DROSOPHILA-GAP-B/source.ginsim.zginml": {
        ("Gt", "Kni", "Gt:Kni"),
        ("Hb", "Gt", "Hb:Gt"),
        ("Hb", "Kni", "Hb:Kni"),
        ("Kr", "Hb", "Kr:Hb"),
    },
    "sources/171_DROSOPHILA-GAP-C/source.ginsim.zginml": {
        ("Hb", "Gt", "Hb:Gt"),
        ("Kr", "Hb", "Kr:Hb"),
    },
    "sources/172_DROSOPHILA-GAP-D/source.ginsim.zginml": {
        ("Gt", "Kr", "Gt:Kr"),
        ("Hb", "Kr", "Hb:Kr:1"),
        ("Hb", "Kr", "Hb:Kr:2"),
        ("Kni", "Kr", "Kni:Kr"),
        ("Kr", "Hb", "Kr:Hb"),
    },
    "sources/176_MYELOFIBROTIC-MICROENVIRONMENT/source.ginsim.zginml": {
        ("PI3KAkt_H", "GSK3B_H", "PI3KAkt_H:GSK3B_H:1"),
        ("PI3KAkt_H", "NfkB_H", "PI3KAkt_H:NfkB_H:1"),
        ("PI3KAkt_MK", "TGFb_MK", "PI3KAkt_MK:TGFb_MK:1"),
    },
    "sources/182_BOOLEAN-CELL-CYCLE/source.ginsim.zginml": {
        ("p27_1", "E2F", "p27_1:E2F"),
    },
    "sources/190_BRAF-TREATMENT-RESPONSE/source.ginsim.zginml": {
        ("ERBB2", "ERBB3", "ERBB2:ERBB3"),
    },
    "sources/191_SEGMENT-POLARITY-1-CELL/source.ginsim.zginml": {
        ("En", "En", "En:En"),
        ("Nkd", "En", "Nkd:En"),
    },
    "sources/192_SEGMENT-POLARITY-6-CELL/source.ginsim.zginml": {
        ("En1", "En1", "En1_En1_0"),
        ("En2", "En2", "En2_En2_0"),
        ("En3", "En3", "En3_En3_0"),
        ("En4", "En4", "En4_En4_0"),
        ("En5", "En5", "En5_En5_0"),
        ("En6", "En6", "En6_En6_0"),
        ("Nkd1", "En1", "Nkd1_En1_0"),
        ("Nkd2", "En2", "Nkd2_En2_0"),
        ("Nkd3", "En3", "Nkd3_En3_0"),
        ("Nkd4", "En4", "Nkd4_En4_0"),
        ("Nkd5", "En5", "Nkd5_En5_0"),
        ("Nkd6", "En6", "Nkd6_En6_0"),
    },
    "sources/194_VULVAR-PRECURSOR-CELLS/source.ginsim.ginml": {
        ("GAP1", "LET60", "GAP1:LET60"),
    },
    "sources/195_CTLA4-PD1-CHECKPOINT-INHIBITORS/source.ginsim.zginml": {
        ("ABL1", "ABL1", "ABL1:ABL1"),
        ("ABL1", "LAT", "ABL1:LAT"),
        ("ABL1", "PLCG1_binding", "ABL1:PLCG1_binding"),
        ("ABL1", "ZAP70", "ABL1:ZAP70"),
        ("CAMK2G", "CARD11", "CAMK2G:CARD11"),
        ("CBL", "LCK_activity", "CBL:LCK_activity"),
        ("CREBBP", "FOS", "CREBBP:FOS"),
        ("CSK", "FYN", "CSK:FYN"),
        ("CTLA4", "AKT1", "CTLA4:AKT1"),
        ("DGKA", "DAG", "DGKA:DAG"),
        ("FYN", "LCK_activity", "FYN:LCK_activity"),
        ("FYN", "PAG1", "FYN:PAG1"),
        ("GAB2", "PTPN11", "GAB2:PTPN11"),
        ("GRAP", "LAT", "GRAP:LAT"),
        ("INF2", "LCK", "INF2:LCK"),
        ("LAT", "INPP5D", "LAT:INPP5D"),
        ("LIME1", "FYN", "LIME1:FYN"),
        ("MAP4K1", "LCP2", "MAP4K1:LCP2"),
        ("MAP4K1", "MAPK1", "MAP4K1:MAPK1"),
        ("PDCD1", "BCL2L1", "PDCD1:BCL2L1"),
        ("PDCD1", "Th2", "PDCD1:Th2"),
        ("PIP2", "ABL1", "PIP2:ABL1"),
        ("PTPN22", "FYN", "PTPN22:FYN"),
        ("f_AKAP5", "Calcineurin", "f_AKAP5:Calcineurin"),
        ("f_ROS", "DUSP1", "f_ROS:DUSP1"),
        ("f_ROS", "DUSP5", "f_ROS:DUSP5"),
        ("f_UNC119", "FYN", "f_UNC119:FYN"),
        ("pY394LCK", "pY394LCK", "pY394LCK:pY394LCK"),
    },
    "sources/196_T-LYMPHOCYTE-SPECIFICATION/source.ginsim.zginml": {
        ("Pu1", "Id3", "Pu1:Id3:2"),
    },
    "sources/197_ANTERIOR-POSTERIOR-BOUNDARY/source.ginsim.zginml": {
        ("CiA_4", "En_4", "CiA_4_En_4_0"),
    },
    "sources/198_PAIR-RULE-MODULE/source.ginsim.zginml": {
        ("Eve", "Prd", "Eve:Prd"),
        ("Ftz", "Ftz", "Ftz:Ftz"),
        ("Ftz", "Odd", "Ftz:Odd"),
        ("Ftz", "Prd", "Ftz:Prd"),
    },
}

# Conflicts in physically reachable assignments.  Counterfactual conflicts are
# deliberately excluded: they are not errors in the original model.
EXPECTED_CONFLICTS = {
    "sources/146_BUDDING-YEAST-FAURE-2009/source.ginsim.zginml": {
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=0, Cdc6=1, Clb2=0", 9, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=0, Cdc6=1, Clb2=1", 9, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=0, Cdc6=1, Clb2=2", 25, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=0, Cdc6=1, Clb2=3", 25, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=0, Clb2=0", 5, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=0, Clb2=1", 5, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=0, Clb2=2", 21, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=0, Clb2=3", 21, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=1, Clb2=0", 13, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=1, Clb2=1", 13, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=1, Clb2=2", 29, "1, 2"),
        ("Swe1", "MBF_SBF=1, Hsl1=0, Sic1=1, Cdc6=1, Clb2=3", 29, "1, 2"),
    },
    "sources/179_MICROENVIRONMENT-CONTROL/source.ginsim.zginml": {
        ("FA", "FAK_SRC=1, ITG_AB=0, PAK=1", 5, "1, 2"),
        ("FA", "FAK_SRC=1, ITG_AB=1, PAK=1", 7, "1, 2, 3"),
        ("FA", "FAK_SRC=2, ITG_AB=0, PAK=1", 5, "1, 2"),
        ("FA", "FAK_SRC=2, ITG_AB=1, PAK=1", 7, "1, 2, 3"),
    },
    "sources/187_MAMMAL-SEX-DETERMINATION-1-CELL/source.ginsim.zginml": {
        ("Sox9", "Sf1=1, b_cat=0, Sox9=2, Foxl2=0, Sry=0", 9, "1, 2"),
        ("Sox9", "Sf1=2, b_cat=0, Sox9=2, Foxl2=0, Sry=0", 9, "1, 2"),
    },
    "sources/188_MAMMAL-SEX-DETERMINATION-2-CELL/source.ginsim.zginml": {
        ("Sox9_p", "Foxl2_p=0, Sf1_p=1, b-cat_p=0, Sry_p=0, Sox9_p=2", 34, "1, 2"),
        ("Sox9_p", "Foxl2_p=0, Sf1_p=2, b-cat_p=0, Sry_p=0, Sox9_p=2", 34, "1, 2"),
        ("Sox9_c", "Foxl2_c=0, Sox9_c=2, b-cat_c=0, Sry_c=0, Sf1_c=1", 34, "1, 2"),
        ("Sox9_c", "Foxl2_c=0, Sox9_c=2, b-cat_c=0, Sry_c=0, Sf1_c=2", 34, "1, 2"),
    },
}

EXPECTED_UNDETERMINED = {
    "sources/179_MICROENVIRONMENT-CONTROL/source.ginsim.zginml": {
        ("ITG_AB", "FA", "ITG_AB:FA"),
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
                inactive, undetermined, conflicts = audit_multivalued(path)
                expected = EXPECTED_MULTIVALUED_INACTIVE.get(relative, set())
            else:
                boolean_files += 1
                inactive = audit(*load_model(path))
                expected = EXPECTED_INACTIVE.get(relative, set())
                undetermined = []
                conflicts = []
            seen.add(relative)
            with self.subTest(model=relative):
                self.assertEqual(inactive, expected)
                notes = (path.parent / "notes.md").read_text()
                if multivalued:
                    self.assertEqual(undetermined, EXPECTED_UNDETERMINED.get(relative, set()))
                    self.assertEqual(conflict_signature(conflicts), EXPECTED_CONFLICTS.get(relative, set()))
                    for source, target, edge_id in inactive:
                        self.assertIn(f"`{source} -> {target}`", notes)
                        self.assertIn(edge_id, notes)
                    for source, target, edge_id in undetermined:
                        self.assertIn(f"`{source} -> {target}`", notes)
                        self.assertIn(edge_id, notes)
                        self.assertIn("undetermined", notes)
                    for conflict in conflicts:
                        self.assertIn(str(conflict), notes)
                else:
                    for source, target in inactive:
                        self.assertIn(f"`{source} -> {target}`", notes)
        self.assertEqual(boolean_files, 42)
        self.assertEqual(multivalued_files, 52)
        expected_paths = (
            set(EXPECTED_INACTIVE)
            | set(EXPECTED_MULTIVALUED_INACTIVE)
            | set(EXPECTED_CONFLICTS)
            | set(EXPECTED_UNDETERMINED)
        )
        self.assertEqual(expected_paths - seen, set())

    def test_confirmed_multivalued_examples(self):
        cases = {
            "085": {
                ("IGF1", "PI3K", "IGF1:PI3K"),
                ("PRDM14", "ETV5", "PRDM14:ETV5"),
                ("Retinol", "PI3K", "Retinol:PI3K"),
                ("bFGF", "PI3K", "bFGF:PI3K"),
            },
            "157": {("IL10R", "STAT3", "IL10R:STAT3")},
            "158": {("CI", "CI", "CI_CI_0")},
            "182": {("p27_1", "E2F", "p27_1:E2F")},
            "198": {
                ("Eve", "Prd", "Eve:Prd"),
                ("Ftz", "Ftz", "Ftz:Ftz"),
                ("Ftz", "Odd", "Ftz:Odd"),
                ("Ftz", "Prd", "Ftz:Prd"),
            },
        }
        for model_id, expected in cases.items():
            with self.subTest(model=model_id):
                source = next((ROOT / "sources").glob(f"{model_id}_*"))
                path = next(iter([*source.glob("*.ginml"), *source.glob("*.zginml")]))
                inactive, _, _ = audit_multivalued(path)
                self.assertEqual(inactive, expected)

    def test_counterfactual_interaction_masks(self):
        for model_id in ["169", "170", "171"]:
            with self.subTest(model=model_id):
                source = next((ROOT / "sources").glob(f"{model_id}_*"))
                path = next(iter([*source.glob("*.ginml"), *source.glob("*.zginml")]))
                inactive, _, _ = audit_multivalued(path)
                self.assertNotIn(("Hb", "Kr", "Hb:Kr:2"), inactive)

        source = ROOT / "sources" / "196_T-LYMPHOCYTE-SPECIFICATION"
        inactive, _, _ = audit_multivalued(source / "source.ginsim.zginml")
        self.assertIn(("Pu1", "Id3", "Pu1:Id3:2"), inactive)
        for target in ["HEB_gene", "Ikaros", "Myb"]:
            self.assertNotIn(("Pu1", target, f"Pu1:{target}:2"), inactive)

    def test_conflicted_edge_is_undetermined(self):
        source = ROOT / "sources" / "179_MICROENVIRONMENT-CONTROL"
        inactive, undetermined, conflicts = audit_multivalued(source / "source.ginsim.zginml")
        self.assertNotIn(("ITG_AB", "FA", "ITG_AB:FA"), inactive)
        self.assertIn(("ITG_AB", "FA", "ITG_AB:FA"), undetermined)
        self.assertTrue(conflicts)
        self.assertIn("undetermined", (source / "notes.md").read_text())

    def test_conflicts_are_reported(self):
        cases = [("146", "Swe1"), ("179", "FA"), ("187", "Sox9"), ("188", "Sox9_p"), ("188", "Sox9_c")]
        for model_id, target in cases:
            with self.subTest(model=model_id, target=target):
                source = next((ROOT / "sources").glob(f"{model_id}_*"))
                path = next(iter([*source.glob("*.ginml"), *source.glob("*.zginml")]))
                result = subprocess.run(
                    [sys.executable, str(ROOT / "check_ginsim.py"), str(path)],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn(f"CONFLICT: {target}", result.stderr)

    def test_identity_self_regulations_and_sbml_inputs(self):
        source = ROOT / "sources" / "194_VULVAR-PRECURSOR-CELLS"
        path = source / "source.ginsim.ginml"
        inactive, _, _ = audit_multivalued(path)
        self.assertEqual(inactive, {("GAP1", "LET60", "GAP1:LET60")})
        notes = (source / "notes.md").read_text()
        self.assertIn("effective identity updates", notes)
        self.assertIn("not classified as inactive original edges", notes)

        namespace = "{http://www.sbml.org/sbml/level3/version1/qual/version1}"

        def transition_inputs(model_id, target):
            model = next((ROOT / "sources").glob(f"{model_id}_*"))
            root = ET.parse(model / "source.multivalued.sbml").getroot()
            transition = next(
                item for item in root.iter(namespace + "transition")
                if item.get(namespace + "id") == f"tr_{target}"
            )
            return {
                item.get(namespace + "qualitativeSpecies")
                for item in transition.findall(namespace + "listOfInputs/" + namespace + "input")
            }

        # These are identity rules in the original model, not inactive edges.
        for target in ["AAPX1", "ADSL1", "ALAG2"]:
            self.assertIn(target, transition_inputs("194", target))
        # The raw self-edges in these two models are absent from the SBML
        # transition inputs, independently confirming the exhaustive findings.
        self.assertNotIn("CI", transition_inputs("158", "CI"))
        self.assertNotIn("Ftz", transition_inputs("198", "Ftz"))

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
