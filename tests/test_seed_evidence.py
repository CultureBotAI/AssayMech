"""Input-distinguishing corruption checks against the actual bounded seed."""
from copy import deepcopy
from pathlib import Path

import pytest

from assaymech.seed_audit import audit, load_inputs, locator_value
from assaymech.validate import validate_record

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def seed_inputs():
    return deepcopy(load_inputs(ROOT))


def test_actual_seed(seed_inputs):
    assert audit(*seed_inputs) == dict(records=12, metpo_role_rows=23, sources=17, cmm_links=4)


@pytest.mark.parametrize("term_id", ["METPO:1007083", "METPO:1000697"])
def test_real_class_cannot_be_assay_identity(seed_inputs, term_id):
    records, _, _, roles, _ = seed_inputs
    record = next(r for r in records if r["id"] == "AssayMech:catalase-test")
    row = next(r for r in roles["rows"] if r["term_id"] == term_id)
    grounding = record["ontology_groundings"][0]
    grounding.update(term_id=term_id, term_name=row["term_name"])
    grounding["evidence"][0]["locator"] = row["source_locator"]
    # Every replaced identifier, label and locator really exists; only its role differs.
    with pytest.raises(ValueError, match="grounding role"):
        audit(*seed_inputs)


def test_real_other_assay_cannot_ground_record(seed_inputs):
    records = seed_inputs[0]
    indole = next(r for r in records if r["id"] == "AssayMech:indole-test")
    catalase = next(r for r in records if r["id"] == "AssayMech:catalase-test")
    catalase["ontology_groundings"] = deepcopy(indole["ontology_groundings"])
    with pytest.raises(ValueError, match="another seed assay"):
        audit(*seed_inputs)


def test_object_property_source_type_is_checked(seed_inputs):
    record = next(r for r in seed_inputs[0] if r["id"] == "AssayMech:ax17-extracted-feii-ferrozine")
    record["ontology_groundings"][0]["entity_type"] = "CLASS"
    with pytest.raises(ValueError, match="entity type"):
        audit(*seed_inputs)


def test_grounding_evidence_must_select_own_real_term(seed_inputs):
    record = next(r for r in seed_inputs[0] if r["id"] == "AssayMech:catalase-test")
    record["ontology_groundings"][0]["evidence"][0]["locator"] = "/graphs/0/nodes/1400"
    with pytest.raises(ValueError, match="own term"):
        audit(*seed_inputs)


def test_cmm_link_cannot_use_another_real_target(seed_inputs):
    records = seed_inputs[0]
    nd = next(r for r in records if r["id"] == "AssayMech:nd-bioleaching-icp-ms")
    fe = next(r for r in records if r["id"] == "AssayMech:ax17-extracted-feii-ferrozine")
    nd["related_records"] = deepcopy(fe["related_records"])
    with pytest.raises(ValueError, match="targets differ"):
        audit(*seed_inputs)


def test_cmm_evidence_must_select_own_target(seed_inputs):
    record = next(r for r in seed_inputs[0] if r["id"] == "AssayMech:ax17-extracted-feii-ferrozine")
    record["related_records"][0]["evidence"][0] = deepcopy(record["related_records"][1]["evidence"][0])
    with pytest.raises(ValueError, match="own target"):
        audit(*seed_inputs)


def test_valid_but_unrelated_primary_study_rejected(seed_inputs):
    records = seed_inputs[0]
    nd = next(r for r in records if r["id"] == "AssayMech:nd-bioleaching-icp-ms")
    bi = next(r for r in records if r["id"] == "AssayMech:fusarium-intracellular-bi-tem-eds")
    nd["method"]["evidence"] = deepcopy(bi["method"]["evidence"])
    with pytest.raises(ValueError, match="different study"):
        audit(*seed_inputs)


def test_primary_license_is_not_inherited_from_cmm(seed_inputs):
    record = next(r for r in seed_inputs[0] if r["id"] == "AssayMech:fusarium-intracellular-bi-tem-eds")
    record["evidence"][0]["source_license"] = "CC-BY-4.0"
    with pytest.raises(ValueError, match="licence differs"):
        audit(*seed_inputs)


@pytest.mark.parametrize("index", ["-1", "01", "-"])
def test_noncanonical_pointer_rejected_even_if_key_retained(index):
    locator = "/graphs/0/nodes/" + index
    with pytest.raises(ValueError, match="canonical"):
        locator_value({"locators": {locator: {"id": "exists"}}}, locator)


def test_precise_pdf_locator_is_bound_to_retained_projection():
    locator = "pdf:page=1-2;section=Theory"
    projection = {"locators": {locator: {"facts": ["Synthetic fixture"]}}}
    assert locator_value(projection, locator) == projection["locators"][locator]
    with pytest.raises(ValueError, match="not retained"):
        locator_value(projection, "pdf:page=3;section=Theory")
    with pytest.raises(ValueError, match="unsupported"):
        locator_value({"locators": {"pdf:page=0;section=Theory": {}}}, "pdf:page=0;section=Theory")


@pytest.mark.parametrize("locator", ["pdf:page=9-2;section=Theory", "pdf:page=2;section=  "])
def test_invalid_retained_pdf_locator(locator):
    with pytest.raises(ValueError, match="invalid PDF locator"):
        locator_value({"locators": {locator: "section"}}, locator)


def test_cmm_bibliography_must_match_primary_identity(seed_inputs):
    source = seed_inputs[2]["curation/sources/cmm-iron.json"]
    source["locators"]["/sources/2"]["url"] = "https://doi.org/10.1128/AEM.71.2.876-882.2005"
    with pytest.raises(ValueError, match="bibliography"):
        audit(*seed_inputs)


@pytest.mark.parametrize("field", ["description", "method", "measurement", "control"])
def test_concept_field_evidence_selects_own_assay(seed_inputs, field):
    record = next(r for r in seed_inputs[0] if r["id"] == "AssayMech:catalase-test")
    if field == "control":
        # A synthetic fixture exercises the optional field; it is not seed science.
        record["controls"] = [{"description": "Binding-only control fixture.",
                               "evidence": deepcopy(record["evidence"])}]
        entries = record["controls"][0]["evidence"]
    else:
        entries = record["evidence"] if field == "description" else record[field]["evidence"]
    assert audit(*seed_inputs)["records"] == 12
    entries[0]["locator"] = "/graphs/0/nodes/1400"  # Actual indole-test node.
    assert record["ontology_groundings"][0]["term_id"] == "METPO:1007080"
    with pytest.raises(ValueError, match="own assay identity"):
        audit(*seed_inputs)


@pytest.mark.parametrize("locator", [
    "xlsx:Summary data!B2", "xlsx:Worker's sheet!XFD1048576", "xlsx:Run!2!a1",
    "xlsx:" + "s" * 31 + "!A1",
])
def test_valid_worksheet_locator(locator):
    assert locator_value({"locators": {locator: "cell"}}, locator) == "cell"


@pytest.mark.parametrize("locator", [
    "xlsx:Data!XFE1", "xlsx:Data!A1048577", "xlsx:Data!AAAA1", "xlsx:Data!A0",
    "xlsx:Data!A01", "xlsx:Bad/title!A1", "xlsx:'Data!A1", "xlsx:Data'!A1",
    "xlsx:" + "s" * 32 + "!A1", "xlsx:!A1",
])
def test_invalid_worksheet_locator(locator):
    with pytest.raises(ValueError, match="invalid worksheet locator"):
        locator_value({"locators": {locator: "cell"}}, locator)


@pytest.mark.parametrize("locator", [
    "html:#fig+2", "html:#3", "html:#table\u00a02", "html:#sec:2",
    "xml:#_réf·2", "xml:#β-section.1",
])
def test_retained_section_id(locator):
    assert locator_value({"locators": {locator: "section"}}, locator) == "section"
    with pytest.raises(ValueError, match="source locator not retained"):
        locator_value({"locators": {}}, locator)


@pytest.mark.parametrize("locator", [
    "xml:#.", "xml:#-section", "xml:#1sec", "xml:#\u0301ref", "html:#two\tparts",
    "html:#two\fparts", "xml:#:section", "xml:#sec:2",
])
def test_invalid_section_id(locator):
    with pytest.raises(ValueError, match="invalid (XML|HTML) section locator"):
        locator_value({"locators": {locator: "section"}}, locator)


def test_outcome_requires_context_only_disposition(seed_inputs):
    outcome = next(row for row in seed_inputs[3]["rows"] if row["curated_role"] == "OUTCOME_CONCEPT")
    outcome["disposition"] = "UNKNOWN"
    with pytest.raises(ValueError, match="METPO role disposition differs"):
        audit(*seed_inputs)


def test_binding_requires_operational_record(seed_inputs):
    selection = seed_inputs[4]
    binding = deepcopy(selection["operational_bindings"][0])
    binding["record_id"] = "AssayMech:absent-fixture"
    selection["operational_bindings"].append(binding)
    with pytest.raises(ValueError, match="operational binding coverage"):
        audit(*seed_inputs)


def test_duplicate_secondary_reference(seed_inputs):
    binding = next(binding for binding in seed_inputs[4]["operational_bindings"]
                   if binding.get("secondary_references"))
    references = binding["secondary_references"]
    references.append(references[0])
    with pytest.raises(ValueError, match="duplicate secondary study"):
        audit(*seed_inputs)


@pytest.mark.parametrize("as_mapping", [True, False], ids=["mapping", "non-string-member"])
def test_secondary_references_require_list_of_strings(seed_inputs, as_mapping):
    binding = next(item for item in seed_inputs[4]["operational_bindings"]
                   if item.get("secondary_references"))
    reference = binding["secondary_references"][0]
    binding["secondary_references"] = {reference: False} if as_mapping else [reference, None]
    with pytest.raises(ValueError, match="secondary_references must be a list of strings"):
        audit(*seed_inputs)


def test_empty_secondary_references_are_valid_for_single_source(seed_inputs):
    binding = next(item for item in seed_inputs[4]["operational_bindings"]
                   if "secondary_references" not in item)
    binding["secondary_references"] = []
    assert audit(*seed_inputs)["records"] == 12


@pytest.mark.parametrize("field", ["measurement", "control"])
def test_pigment_evidence_rejects_an_undeclared_study(seed_inputs, field):
    records = {record["id"]: record for record in seed_inputs[0]}
    pigment = records["AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay"]
    unrelated = records["AssayMech:nd-bioleaching-icp-ms"]["method"]["evidence"][0]
    part = pigment["measurement"] if field == "measurement" else pigment["controls"][0]
    part["evidence"].append(deepcopy(unrelated))
    with pytest.raises(ValueError, match="cites an undeclared study"):
        audit(*seed_inputs)


def test_operational_causal_edge_rejects_an_undeclared_study(seed_inputs):
    records = {record["id"]: record for record in seed_inputs[0]}
    ax17 = records["AssayMech:ax17-extracted-feii-ferrozine"]
    unrelated = records["AssayMech:nd-bioleaching-icp-ms"]["measurement"]["evidence"][0]
    ax17["causal_graph"]["edges"][0]["evidence"] = [deepcopy(unrelated)]
    with pytest.raises(ValueError, match="causal edge cites an undeclared study"):
        audit(*seed_inputs)


def test_declared_secondary_study_can_be_used_only_by_causal_edge(seed_inputs):
    # Binding-only fixture; declaring a source here is not scientific support.
    records = {record["id"]: record for record in seed_inputs[0]}
    ax17 = records["AssayMech:ax17-extracted-feii-ferrozine"]
    secondary = records["AssayMech:nd-bioleaching-icp-ms"]["measurement"]["evidence"][0]
    binding = next(item for item in seed_inputs[4]["operational_bindings"]
                   if item["record_id"] == ax17["id"])
    binding["secondary_references"] = [secondary["reference"]]
    ax17["causal_graph"]["edges"][0]["evidence"] = [deepcopy(secondary)]
    assert audit(*seed_inputs)["records"] == 12


def test_pigment_gap_cannot_leave_stale_inventory_membership(seed_inputs):
    pigment = next(record for record in seed_inputs[0]
                   if record["id"] == "AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay")
    del pigment["ontology_groundings"]
    pigment["research_gaps"].append({"scope": "metpo", "reason": "Fixture with an unresolved mapping."})
    validate_record(pigment)
    with pytest.raises(ValueError, match="seed_ids differ from actual record groundings"):
        audit(*seed_inputs)


def test_duplicate_seeded_member_rejected(seed_inputs):
    row = next(row for row in seed_inputs[3]["rows"] if row["term_id"] == "METPO:2000202")
    row["seed_ids"].append(row["seed_ids"][0])
    with pytest.raises(ValueError, match="duplicate assay ID in METPO role inventory"):
        audit(*seed_inputs)


def test_seed_ids_require_list_for_seeded_member(seed_inputs):
    row = next(row for row in seed_inputs[3]["rows"] if row["term_id"] == "METPO:2000202")
    row["seed_ids"] = {row["seed_ids"][0]: False}
    with pytest.raises(ValueError, match="seed_ids must be a list of strings"):
        audit(*seed_inputs)


@pytest.mark.parametrize("invalid", ["", [None]], ids=["empty-string", "non-string-member"])
def test_seed_ids_require_list_of_strings_for_context_only_term(seed_inputs, invalid):
    row = next(row for row in seed_inputs[3]["rows"] if row["disposition"] == "CONTEXT_ONLY")
    row["seed_ids"] = invalid
    with pytest.raises(ValueError, match="seed_ids must be a list of strings"):
        audit(*seed_inputs)
