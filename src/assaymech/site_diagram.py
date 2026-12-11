"""Lay out a validated measurement DAG for the static record template."""
from collections import defaultdict
from graphlib import TopologicalSorter
from textwrap import wrap


def diagram_layout(graph):
    nodes = {node["node_id"]: node for node in graph["nodes"]}
    incoming, outgoing = defaultdict(list), defaultdict(list)
    order = TopologicalSorter()
    for node_id in nodes:
        order.add(node_id)
    for edge in graph["edges"]:
        source, target = edge["source"], edge["target"]
        order.add(target, source)
        outgoing[source].append(edge)
        incoming[target].append(edge)

    # The incoming arrowheads and outgoing labels each have a separate port.
    # The boxes and relation labels occupy the same columns throughout the record.
    placed_nodes, ports = [], {}
    y = 8
    for node_id in order.static_order():
        node = nodes[node_id]
        lines = wrap(node["label"], width=20) or [node_id]
        height = max(35 + 18 * len(lines), 16 + 23 * (len(incoming[node_id]) + len(outgoing[node_id])))
        placed_nodes.append(dict(node, y=y, height=height, lines=lines))
        for i, edge in enumerate(incoming[node_id] + outgoing[node_id]):
            ports[edge["edge_id"], node_id] = y + 18 + i * 23
        y += height + 14

    # Non-overlapping routes share a vertical lane. Branches, convergences and
    # parallel edges retain their individual endpoints and evidence links.
    placed_edges, lane_ends = [], []
    for node in placed_nodes:
        for edge in outgoing[node["node_id"]]:
            start = ports[edge["edge_id"], edge["source"]]
            end = ports[edge["edge_id"], edge["target"]]
            lane = next((i for i, previous in enumerate(lane_ends) if previous < start), len(lane_ends))
            if lane == len(lane_ends):
                lane_ends.append(end)
            else:
                lane_ends[lane] = end
            placed_edges.append(dict(edge, start=start, end=end, bend=300 + 18 * lane,
                                     source_label=nodes[edge["source"]]["label"],
                                     target_label=nodes[edge["target"]]["label"]))
    return dict(nodes=placed_nodes, edges=placed_edges, width=308 + 18 * len(lane_ends), height=y)
