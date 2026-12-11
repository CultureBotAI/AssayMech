"""Assay signal graphs reject broken causality and unsupported edge shapes."""

from copy import deepcopy
from pathlib import Path

import pytest
from jsonschema import ValidationError

from assaymech.validate import load, validate_record

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def graph_record():
    record = load((ROOT / "data/assays/catalase-test.yaml").read_text())
    evidence = [{"reference": "https://example.org/synthetic", "title": "Synthetic fixture",
                 "claim": "Test only", "locator": "fixture"}]
    record["causal_graph"] = {
        "scope": "Synthetic graph; no scientific claim.",
        "nodes": [
            {"node_id": "reaction", "label": "Reaction", "kind": "PROCESS"},
            {"node_id": "product", "label": "Product", "kind": "MATERIAL"},
            {"node_id": "signal", "label": "Signal", "kind": "READOUT"},
        ],
        "edges": [
            {"edge_id": "formation", "source": "reaction", "target": "product",
             "relation": "PRODUCES", "mechanism": "Synthetic product formation",
             "conditions": "Fixture conditions", "evidence": deepcopy(evidence)},
            {"edge_id": "detection", "source": "product", "target": "signal",
             "relation": "DETECTED_AS", "mechanism": "Synthetic signal generation",
             "conditions": "Fixture detection conditions", "evidence": deepcopy(evidence)},
        ],
        "limitations": ["Synthetic fixture only"],
    }
    return record


@pytest.mark.parametrize("product_kind", ["MATERIAL", "STATE"])
def test_valid_causal_graph(graph_record, product_kind):
    graph_record["causal_graph"]["nodes"][1]["kind"] = product_kind
    validate_record(graph_record)


def test_two_signal_chains_must_be_connected(graph_record):
    graph = graph_record["causal_graph"]
    graph["nodes"].extend([dict(node, node_id="other_" + node["node_id"])
                           for node in graph["nodes"]])
    graph["edges"].extend([dict(edge, edge_id="other_" + edge["edge_id"],
                                source="other_" + edge["source"], target="other_" + edge["target"])
                           for edge in graph["edges"]])
    with pytest.raises(ValueError, match="graph must be connected"):
        validate_record(graph_record)
    # Both chains can contribute to a shared signal while also having distinct readouts.
    graph["edges"].append(dict(graph["edges"][1], edge_id="shared_signal", target="other_signal"))
    validate_record(graph_record)


@pytest.mark.parametrize("source_kind, target_kind", [("MATERIAL", "MATERIAL"), ("PROCESS", "PROCESS")])
def test_produces_requires_process_and_product(graph_record, source_kind, target_kind):
    graph = graph_record["causal_graph"]
    graph["nodes"][0]["kind"] = source_kind
    graph["nodes"][1]["kind"] = target_kind
    graph["nodes"].append({"node_id": "earlier", "label": "Earlier process", "kind": "PROCESS"})
    graph["edges"].append(dict(graph["edges"][0], edge_id="prior", source="earlier",
                               target="reaction", relation="CAUSES"))
    with pytest.raises(ValueError, match="PRODUCES must connect a process to a material or state"):
        validate_record(graph_record)


@pytest.mark.parametrize("identifier", ["node_id", "edge_id"])
def test_graph_identifier_rejects_trailing_newline(graph_record, identifier):
    graph = graph_record["causal_graph"]
    if identifier == "node_id":
        graph["nodes"][0][identifier] += "\n"
        graph["edges"][0]["source"] = graph["nodes"][0][identifier]
    else:
        graph["edges"][0][identifier] += "\n"
    with pytest.raises(ValidationError) as raised:
        validate_record(graph_record)
    assert raised.value.validator == "pattern"
    assert raised.value.path[-1] == identifier


def test_current_corpus_has_valid_signal_graphs():
    paths = sorted((ROOT / "data/assays").glob("*.yaml"))
    assert paths, "a graph-coverage check must not pass on an empty inventory"
    for path in paths:
        record = load(path.read_text())
        assert "causal_graph" in record, f"unfinished graph curation: {path.name}"
        validate_record(record)


@pytest.mark.parametrize("defect, message", [
    ("duplicate_node", "duplicate causal node"),
    ("duplicate_edge", "duplicate causal edge"),
    ("duplicate_pair", "duplicate causal node pair"),
    ("dangling", "absent node"),
    ("self_edge", "self-edge"),
    ("cycle", "acyclic"),
    ("orphan", "path to a readout"),
    ("orphan_readout", "path to a readout"),
    ("reverse_inference", "readout must be terminal"),
    ("wrong_detection_target", "DETECTED_AS"),
    ("wrong_readout_relation", "DETECTED_AS"),
    ("no_process", "needs a process"),
    ("no_readout", "needs a readout"),
])
def test_reject_broken_causal_graph(graph_record, defect, message):
    graph = graph_record["causal_graph"]
    nodes, edges = graph["nodes"], graph["edges"]
    if defect == "duplicate_node":
        nodes.append(deepcopy(nodes[0]))
    elif defect == "duplicate_edge":
        edges[1]["edge_id"] = edges[0]["edge_id"]
    elif defect == "duplicate_pair":
        edges.append(dict(edges[0], edge_id="second_formation"))
    elif defect == "dangling":
        edges[0]["target"] = "missing"
    elif defect == "self_edge":
        edges[0]["target"] = "reaction"
    elif defect == "cycle":
        edges.append(dict(edges[0], edge_id="back", source="product", target="reaction", relation="CAUSES"))
    elif defect in {"orphan", "orphan_readout"}:
        nodes.append({"node_id": "unused", "label": "Unused",
                      "kind": "READOUT" if defect == "orphan_readout" else "STATE"})
    elif defect == "reverse_inference":
        edges.append(dict(edges[0], edge_id="inference", source="signal", target="reaction"))
    elif defect == "wrong_detection_target":
        edges[0]["relation"] = "DETECTED_AS"
    elif defect == "wrong_readout_relation":
        edges[1]["relation"] = "CAUSES"
    elif defect == "no_process":
        nodes[0]["kind"] = "STATE"
    elif defect == "no_readout":
        nodes[2]["kind"] = "STATE"
        edges[1]["relation"] = "CAUSES"
    with pytest.raises(ValueError, match=message):
        validate_record(graph_record)


@pytest.mark.parametrize("defect", ["no_evidence", "no_locator", "no_conditions", "empty_scope",
                                   "no_limits", "unknown_graph", "unknown_node", "unknown_edge",
                                   "unknown_evidence", "bad_relation", "bad_kind"])
def test_reject_unscoped_or_unsupported_shapes(graph_record, defect):
    graph = graph_record["causal_graph"]
    edge = graph["edges"][0]
    if defect == "no_evidence":
        edge["evidence"] = []
    elif defect == "no_locator":
        edge["evidence"][0].pop("locator")
    elif defect == "no_conditions":
        edge.pop("conditions")
    elif defect == "empty_scope":
        graph["scope"] = " "
    elif defect == "no_limits":
        graph["limitations"] = []
    elif defect.startswith("unknown_"):
        target = {"unknown_graph": graph, "unknown_node": graph["nodes"][0],
                  "unknown_edge": edge, "unknown_evidence": edge["evidence"][0]}[defect]
        target["unknown"] = "not allowed"
    elif defect == "bad_relation":
        edge["relation"] = "ASSOCIATED_WITH"
    elif defect == "bad_kind":
        graph["nodes"][0]["kind"] = "POSITIVE_ORGANISM"
    with pytest.raises(Exception):
        validate_record(graph_record)
