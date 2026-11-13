"""Tests for celltype-ontology-mapper.

Run with: pytest skills/celltype-ontology-mapper/tests/ -v

No network: every test runs against the verbatim Cell Ontology subset in
examples/ (provenance in examples/cl_subset.provenance.json) or a small
synthetic OBO built inside the test.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import random
import re
import subprocess
import sys
from pathlib import Path

import pytest
from hypothesis import example, given, settings
from hypothesis import strategies as st

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPT = SKILL_DIR / "celltype_ontology_mapper.py"
EXAMPLES = SKILL_DIR / "examples"
PROVENANCE = json.loads((EXAMPLES / "cl_subset.provenance.json").read_text())
SUBSET = EXAMPLES / PROVENANCE["subset_file"]
LABELS = EXAMPLES / "synthetic_celltype_labels.tsv"
CURATIONS = EXAMPLES / "synthetic_curations.tsv"


def _load():
    spec = importlib.util.spec_from_file_location("celltype_ontology_mapper", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["celltype_ontology_mapper"] = mod
    spec.loader.exec_module(mod)
    return mod


m = _load()


@pytest.fixture(scope="module")
def onto():
    return m.parse_obo(SUBSET.read_text(encoding="utf-8"))


def _rows():
    with LABELS.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def _by_id(results):
    return {r.subject_id: r for r in results}


def _obo(terms: list[dict], version: str = "test/releases/2000-01-01/test.owl") -> str:
    out = [f"format-version: 1.2\ndata-version: {version}\n"]
    for t in terms:
        lines = ["[Term]", f"id: {t['id']}", f"name: {t['name']}"]
        if t.get("def"):
            lines.append(f'def: "{t["def"]}" []')
        for text, scope in t.get("synonyms", []):
            lines.append(f'synonym: "{text}" {scope} []')
        for parent in t.get("is_a", []):
            lines.append(f"is_a: {parent} ! parent")
        if t.get("obsolete"):
            lines.append("is_obsolete: true")
        for r in t.get("replaced_by", []):
            lines.append(f"replaced_by: {r}")
        out.append("\n".join(lines))
    return "\n\n".join(out) + "\n"


# --------------------------------------------------------------------------- parsing


class TestOboParser:
    def test_reads_version_and_term_count(self, onto):
        assert onto.version == PROVENANCE["data_version"]
        assert len(onto.terms) == PROVENANCE["term_count"]

    def test_reads_names_synonyms_and_is_a(self, onto):
        mic = onto.terms["CL:0000129"]
        assert mic.name == "microglial cell"
        assert ("microglia", "RELATED") in mic.synonyms
        assert onto.terms["CL:0002605"].is_a == ["CL:0012000", "CL:1001579"]
        assert onto.is_descendant_or_self("CL:0002605", "CL:0000127")
        assert onto.terms["CL:4042008"].definition.startswith("A cell type located in the first layer")

    def test_obsolete_and_replaced_by(self):
        o = m.parse_obo(_obo([
            {"id": "CL:0000001", "name": "root"},
            {"id": "CL:0000002", "name": "old", "obsolete": True, "replaced_by": ["CL:0000001"]},
        ]))
        assert o.terms["CL:0000002"].obsolete is True
        assert o.terms["CL:0000002"].replaced_by == ["CL:0000001"]

    def test_non_term_stanzas_are_ignored(self):
        text = _obo([{"id": "CL:0000001", "name": "root"}]) + "\n[Typedef]\nid: part_of\nname: part of\n"
        assert set(m.parse_obo(text).terms) == {"CL:0000001"}


_name = st.text(alphabet="abcdefghijklmnopqrstuvwxyz ", min_size=1, max_size=24).map(str.strip).filter(bool)


@st.composite
def _term_dags(draw):
    n = draw(st.integers(min_value=1, max_value=12))
    terms = []
    for i in range(n):
        parents = draw(st.lists(st.integers(min_value=0, max_value=max(i - 1, 0)), max_size=2, unique=True)) if i else []
        terms.append({"id": f"CL:{i:07d}", "name": draw(_name), "is_a": [f"CL:{p:07d}" for p in parents]})
    return terms


@settings(deadline=None, max_examples=60)
@given(_term_dags())
def test_property_obo_round_trip(terms):
    o = m.parse_obo(_obo(terms))
    assert set(o.terms) == {t["id"] for t in terms}
    for t in terms:
        assert o.terms[t["id"]].name == t["name"]
        assert sorted(o.terms[t["id"]].is_a) == sorted(t["is_a"])


@settings(deadline=None, max_examples=60)
@given(_term_dags())
def test_property_ancestors_are_transitive_and_exclude_self(terms):
    o = m.parse_obo(_obo(terms))
    for tid in o.terms:
        anc = o.ancestors(tid)
        assert tid not in anc
        for a in anc:
            assert o.ancestors(a) <= anc
            assert o.is_descendant_or_self(tid, a)
        assert o.is_descendant_or_self(tid, tid)


# --------------------------------------------------------------------------- normalisation


@given(st.text(max_size=60))
@example("<&\x1bS")  # singularising removed the token's only letter, so a second pass dropped it
def test_property_normalise_is_idempotent(text):
    once = m.normalise_label(text)
    assert m.normalise_label(once) == once


@pytest.mark.parametrize("label, expected", [
    ("Astrocytes", "astrocyte"),
    ("OPCs", "opc"),
    ("Ex1 : CUX2-SERPINE2-LAMP5", "cux2 serpine2 lamp5"),
    ("Fibrous astrocytes (white matter)", "fibrous astrocyte"),
    ("Microglia (Mic) / MICROGLIA", "microglia"),
])
def test_normalise_label_examples(label, expected):
    assert m.normalise_label(label) == expected


def test_marker_extraction_reads_label_and_column():
    assert m.extract_markers("In4 : LHX6-SST-MSR1", "") == ["LHX6", "SST", "MSR1"]
    assert m.extract_markers("Astrocytes", "GFAP; AQP4") == ["GFAP", "AQP4"]


@pytest.mark.parametrize("label", ["Astrocyte-neuron doublets", "Unassigned", "NONE (unannotated nuclei)",
                                   "Oli_microglia / OLI_MICROGLIA", "low quality", "Ambiguous"])
def test_non_cell_type_labels_are_recognised(label):
    assert m.non_cell_type_reason(label, "Removed as contaminant" if "OLI" in label else "") is not None


@pytest.mark.parametrize("label", ["Astrocytes", "Microglia", "In_SST : LHX6-SST", "Reactive astrocytes"])
def test_cell_type_labels_are_not_rejected(label):
    assert m.non_cell_type_reason(label, "") is None


# --------------------------------------------------------------------------- mapping


EXPECTED_DEMO = {
    "DEMO:01": ("CL:0002605", "skos:exactMatch"),
    "DEMO:02": ("CL:0000129", "skos:exactMatch"),
    "DEMO:03": ("CL:0000128", "skos:exactMatch"),
    "DEMO:04": ("CL:0002453", "skos:exactMatch"),
    "DEMO:05": ("CL:1001602", "skos:exactMatch"),
    "DEMO:06": ("CL:2000043", "skos:exactMatch"),
    "DEMO:07": ("CL:0000679", "skos:closeMatch"),
    "DEMO:08": ("CL:0010011", "skos:closeMatch"),
    "DEMO:09": ("CL:4023017", "skos:broadMatch"),
    "DEMO:10": ("CL:4023018", "skos:broadMatch"),
    "DEMO:11": ("CL:4030059", "skos:broadMatch"),
    "DEMO:12": ("CL:4023041", "skos:broadMatch"),
    "DEMO:13": ("CL:0002605", "skos:broadMatch"),
    "DEMO:14": ("CL:0000129", "skos:broadMatch"),
    "DEMO:16": ("sssom:NoTermFound", "skos:exactMatch"),
    "DEMO:17": ("sssom:NoTermFound", "skos:exactMatch"),
}


class TestProposals:
    def test_demo_labels_map_as_expected(self, onto):
        got = _by_id(m.map_rows(_rows(), onto))
        for sid, (obj, pred) in EXPECTED_DEMO.items():
            assert (got[sid].object_id, got[sid].predicate_id) == (obj, pred), sid

    def test_shared_marker_does_not_cross_parent_lineage(self, onto):
        # LAMP5 marks L2/3 IT neurons and lamp5 interneurons; the parent decides.
        r = _by_id(m.map_rows(_rows(), onto))["DEMO:11"]
        assert r.object_id != "CL:4023011"
        assert onto.is_descendant_or_self(r.object_id, "CL:0000679")

    def test_species_and_region_variants_are_not_chosen(self, onto):
        got = _by_id(m.map_rows(_rows(), onto))
        chosen = {r.object_id for r in got.values()}
        for avoided in ("CL:4072027", "CL:4042037", "CL:4072037", "CL:4023047", "CL:4072043"):
            assert avoided not in chosen

    def test_exact_match_with_stripped_qualifier_goes_to_review(self, onto):
        r = _by_id(m.map_rows(_rows(), onto))["DEMO:15"]
        assert r.object_id == "CL:4042008"
        assert r.status == "needs-review"

    def test_state_qualifiers_are_broad_and_flagged(self, onto):
        r = _by_id(m.map_rows(_rows(), onto))["DEMO:13"]
        assert r.predicate_id == "skos:broadMatch"
        assert "state" in r.comment.lower()

    def test_candidates_carry_definitions_for_review(self, onto):
        cands = m.candidates({"label": "Fibrous astrocytes (white matter)"}, onto, top_k=3)
        assert cands[0].object_id == "CL:4042008"
        assert "first layer" in cands[0].definition

    def test_parent_consistency_uses_base_term(self, onto):
        # pvalb GABAergic interneuron is NOT under 'cerebral cortex GABAergic interneuron'
        # in CL, so checking against the tissue-refined parent would flag a false error.
        results = m.map_rows(_rows(), onto)
        issues = m.check_consistency(results, onto)
        assert not [i for i in issues if i["subject_id"] == "DEMO:10"]

    def test_inconsistent_curation_is_flagged(self, onto):
        rows = _rows()
        cur = [{"subject_id": "DEMO:10", "subject_label": "In_PVALB : LHX6-PVALB", "object_id": "CL:0000127",
                "predicate_id": "skos:broadMatch", "confidence": "0.9", "justification": "deliberately wrong"}]
        results, errors = m.apply_curations(m.map_rows(rows, onto), cur, onto)
        assert not errors
        issues = m.check_consistency(results, onto)
        assert [i for i in issues if i["subject_id"] == "DEMO:10"]


class TestLessonsFromRealData:
    """Each case below was mis-mapped in the first run on four published cortex studies."""

    def _one(self, onto, **row):
        row.setdefault("subject_id", "X:1")
        row.setdefault("tissue", "cerebral cortex")
        row.setdefault("species", "human")
        (r,) = m.map_rows([row], onto)
        return r

    def test_location_restricted_definition_blocks_auto_accept(self, onto):
        # 'fibrous astrocytes' with no parenthetical still matches a layer-1-only CL term.
        r = self._one(onto, label="fibrous astrocytes", parent_class="Astrocytes")
        assert r.object_id == "CL:4042008" and r.status == "needs-review"
        assert "definition" in r.comment.lower()

    def test_tissue_qualified_definition_matching_context_stays_auto(self, onto):
        r = self._one(onto, label="Astrocytes")
        assert (r.object_id, r.status) == ("CL:0002605", "auto")

    def test_forebrain_context_does_not_claim_cortex(self, onto):
        # Studies that dissected cortex with underlying white matter.
        assert self._one(onto, label="Astrocytes", tissue="forebrain").object_id == "CL:0012000"
        assert self._one(onto, label="Pericytes", tissue="forebrain").object_id == "CL:2000043"
        assert self._one(onto, label="Inhibitory neurons", tissue="forebrain").object_id == "CL:0011005"

    def test_marker_named_subclass_beats_class_level_equivalence(self, onto):
        r = self._one(onto, label="VIP_Inhib", parent_class="Inhibitory neurons")
        assert r.object_id == "CL:4023016"

    def test_earliest_marker_in_hierarchical_label_wins_ties(self, onto):
        # LHX6 > SST > NPY: the SST subclass, not 'NPY interneuron'.
        r = self._one(onto, label="In9 : LHX6-SST-NPY", parent_class="Inhibitory neuron")
        assert r.object_id == "CL:4023017"

    def test_unmatched_state_label_falls_back_to_parent_class(self, onto):
        r = self._one(onto, label="CX3CR1 (homeostatic)", parent_class="Microglia")
        assert (r.object_id, r.predicate_id) == ("CL:0000129", "skos:broadMatch")
        assert "parent" in r.comment.lower()

    def test_named_subclass_is_not_pushed_to_a_finer_marker_term(self, onto):
        # 'VIP IN' is the VIP subclass itself; 'spiny VIP neuron' is not supported by the label.
        r = self._one(onto, label="VIP IN", parent_class="Inhibitory neuron", tissue="forebrain")
        assert r.object_id == "CL:4023016"

    def test_fuzzy_hit_on_a_generic_token_does_not_beat_parent(self, onto):
        # 'SV2C IN' shares only 'IN' with 'VIP IN'; no CL class is named for SV2C.
        r = self._one(onto, label="SV2C IN", parent_class="Inhibitory neuron", tissue="forebrain")
        assert r.object_id == "CL:0011005"

    def test_weak_lexical_hit_does_not_beat_parent(self, onto):
        # 'reactive' fuzzily hit 'mature microglial cell' (amoeboid, antigen-presenting).
        r = self._one(onto, label="AIF1 (reactive)", parent_class="Microglia")
        assert r.object_id == "CL:0000129"


def test_property_result_does_not_depend_on_term_order(onto):
    stanzas = ["[Term]\n" + s for s in SUBSET.read_text(encoding="utf-8").split("[Term]\n")[1:]]
    header = SUBSET.read_text(encoding="utf-8").split("[Term]\n")[0]
    baseline = {r.subject_id: r.object_id for r in m.map_rows(_rows(), onto)}
    rng = random.Random(7)
    for _ in range(5):
        rng.shuffle(stanzas)
        shuffled = m.parse_obo(header + "\n".join(s.rstrip() + "\n" for s in stanzas))
        assert {r.subject_id: r.object_id for r in m.map_rows(_rows(), shuffled)} == baseline


def test_input_aliases_from_extraction_tables(onto):
    rows = [{"gse": "GSE1", "study": "s", "cell_type_label": "Astrocytes", "parent_class": "-"}]
    (r,) = m.map_rows(m.normalise_input_rows(rows), onto)
    assert r.subject_label == "Astrocytes"
    assert r.subject_id.startswith("GSE1")


# --------------------------------------------------------------------------- curations


class TestCurations:
    def _cur(self, **kw):
        base = {"subject_id": "DEMO:15", "subject_label": "Fibrous astrocytes (white matter)",
                "object_id": "CL:0000127", "predicate_id": "skos:broadMatch", "confidence": "0.9",
                "justification": "definition mismatch"}
        base.update(kw)
        return [base]

    def test_valid_curation_overrides_proposal(self, onto):
        results, errors = m.apply_curations(m.map_rows(_rows(), onto), self._cur(), onto)
        assert not errors
        r = _by_id(results)["DEMO:15"]
        assert (r.object_id, r.predicate_id, r.status) == ("CL:0000127", "skos:broadMatch", "curated")
        assert r.mapping_justification == "semapv:ManualMappingCuration"

    @pytest.mark.parametrize("field, value, fragment", [
        ("object_id", "CL:9999999", "not in ontology"),
        ("predicate_id", "owl:sameAs", "predicate"),
        ("confidence", "1.5", "confidence"),
        ("justification", "", "justification"),
        ("subject_id", "DEMO:99", "no input row"),
    ])
    def test_invalid_curations_are_rejected(self, onto, field, value, fragment):
        _, errors = m.apply_curations(m.map_rows(_rows(), onto), self._cur(**{field: value}), onto)
        assert errors and fragment in errors[0]

    def test_obsolete_curation_target_names_replacement(self):
        o = m.parse_obo(_obo([
            {"id": "CL:0000001", "name": "astrocyte"},
            {"id": "CL:0000002", "name": "old astrocyte", "obsolete": True, "replaced_by": ["CL:0000001"]},
        ]))
        res = m.map_rows([{"subject_id": "X:1", "label": "astrocyte"}], o)
        _, errors = m.apply_curations(res, [{"subject_id": "X:1", "subject_label": "astrocyte",
                                              "object_id": "CL:0000002", "predicate_id": "skos:exactMatch",
                                              "confidence": "1", "justification": "test"}], o)
        assert errors and "obsolete" in errors[0] and "CL:0000001" in errors[0]


# --------------------------------------------------------------------------- outputs


def test_sssom_output_is_well_formed(onto, tmp_path):
    results, _ = m.apply_curations(m.map_rows(_rows(), onto), m.read_tsv(CURATIONS), onto)
    path = m.write_sssom(tmp_path / "mapping.sssom.tsv", results, onto)
    text = path.read_text(encoding="utf-8")
    meta = [l for l in text.splitlines() if l.startswith("#")]
    for key in ("#curie_map:", "#mapping_set_id:", "#license:", "#object_source_version:"):
        assert any(l.startswith(key) for l in meta), key
    body = list(csv.DictReader([l for l in text.splitlines() if not l.startswith("#")], delimiter="\t"))
    assert len(body) == len(_rows())
    for col in ("subject_id", "subject_label", "predicate_id", "object_id", "object_label",
                "mapping_justification", "confidence"):
        assert col in body[0]
    assert all(re.fullmatch(r"(CL:\d{7}|sssom:NoTermFound)", r["object_id"]) for r in body)


def test_demo_provenance_matches_subset(onto):
    assert re.search(r"^data-version: (\S+)", SUBSET.read_text(), re.M).group(1) == PROVENANCE["data_version"]
    for tid in PROVENANCE["seed_terms"]:
        assert tid in onto.terms
    for obj, _ in EXPECTED_DEMO.values():
        assert obj == "sssom:NoTermFound" or obj in onto.terms


def _parse_output_contract(skill_md: Path) -> list[str]:
    text = skill_md.read_text()
    mm = re.search(r"##\s*Output Structure\s*\n+```[^\n]*\n(.*?)\n```", text, re.S)
    if not mm:
        return []
    files, parents = [], {}
    for raw in mm.group(1).splitlines():
        if not raw.strip():
            continue
        parts = re.split(r"\s+#", raw, maxsplit=1)
        entry, comment = parts[0], (parts[1] if len(parts) > 1 else "")
        pm = re.match(r"^([\s│├└─]*)(.*)$", entry)
        prefix, name = pm.group(1), pm.group(2).strip()
        depth = len(prefix) // 4
        if not name or depth == 0:
            continue
        if name.endswith("/"):
            parents[depth] = name.rstrip("/")
            for d in [k for k in parents if k > depth]:
                del parents[d]
            continue
        if "optional" in comment.lower():
            continue
        rel = "/".join(parents[d] for d in sorted(parents) if d < depth)
        files.append(f"{rel}/{name}" if rel else name)
    return files


class TestCli:
    def test_demo_runs_and_writes_result(self, tmp_path):
        before = sorted(p.name for p in SKILL_DIR.rglob("*") if "__pycache__" not in p.parts)
        proc = subprocess.run([sys.executable, str(SCRIPT), "--demo", "--output", str(tmp_path)],
                              capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr
        result = json.loads((tmp_path / "result.json").read_text())
        assert result["summary"]["rows"] == 17
        assert result["summary"]["curation_errors"] == 0
        report = (tmp_path / "report.md").read_text()
        assert "not a medical device" in report
        after = sorted(p.name for p in SKILL_DIR.rglob("*") if "__pycache__" not in p.parts)
        assert before == after, "demo wrote into the skill folder"

    def test_bad_curation_fails_loudly(self, tmp_path):
        bad = tmp_path / "bad.tsv"
        bad.write_text("subject_id\tsubject_label\tobject_id\tpredicate_id\tconfidence\tjustification\n"
                       "DEMO:01\tAstrocytes\tCL:9999999\tskos:exactMatch\t1\tx\n")
        proc = subprocess.run([sys.executable, str(SCRIPT), "--input", str(LABELS), "--ontology", str(SUBSET),
                               "--curations", str(bad), "--output", str(tmp_path / "out")],
                              capture_output=True, text=True)
        assert proc.returncode != 0
        assert "CL:9999999" in (tmp_path / "out" / "report.md").read_text()


class TestOutputContract:
    """Every artifact promised in SKILL.md '## Output Structure' must be produced."""

    def test_documented_outputs_are_produced(self, tmp_path):
        promised = _parse_output_contract(SKILL_DIR / "SKILL.md")
        assert promised, "no parseable Output Structure"
        proc = subprocess.run([sys.executable, str(SCRIPT), "--demo", "--output", str(tmp_path)],
                              capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr
        missing = [p for p in promised if not (tmp_path / p).exists()]
        assert not missing, "promised but not produced: " + ", ".join(missing)
