"""Assay signal graphs reject broken causality and unsupported edge shapes."""

from copy import deepcopy
from pathlib import Path

import pytest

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


def test_valid_causal_graph(graph_record):
    validate_record(graph_record)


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
        edges.append(dict(edges[0], edge_id="back", source="product", target="reaction"))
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
