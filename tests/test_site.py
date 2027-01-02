"""Exercise real HTML output, provenance, unsafe inputs and deployment boundaries."""
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path
from xml.etree import ElementTree

import pytest
import yaml

from assaymech.claw_facets.facets import verify
from assaymech.content_facets import PROFILE, record_vector
from assaymech.site import build, check_site, render_environment, safe_url


@pytest.mark.parametrize(("reference", "expected"), [
    ("https://doi.org/10.1000/example", "+"),
    ("https://dx.doi.org/10.1000/example", "+"),
    ("https://www.ncbi.nlm.nih.gov/pubmed/12345/", "+"),
    ("https://ncbi.nlm.nih.gov/pmc/articles/PMC12345/", "+"),
    ("ftp://doi.org/10.1000/example", "-"),
    ("https://doi.org:8810/10.1000/example", "-"),
    ("https://doi.org/10.1000///", "-"),
    ("https://pubmed.ncbi.nlm.nih.gov/12345/", "+"),
    ("https://pmc.ncbi.nlm.nih.gov/articles/PMC12345/", "+"),
    ("https://doi.org/help", "-"),
    ("https://pubmed.ncbi.nlm.nih.gov/about/", "-"),
    ("https://pubmed.ncbi.nlm.nih.gov/?term=metadata", "-"),
    ("https://pmc.ncbi.nlm.nih.gov/articles/overview/", "-"),
    ("https://doi.org/10.1000/", "-"),
    ("https://name@doi.org/10.1000/example", "-"),
])
def test_publication_link_requires_an_identified_resource(reference, expected):
    assert record_vector({"evidence": [{"reference": reference}]})[2] == expected


def test_displayed_record_content_uses_only_assessed_metadata():
    assert record_vector({"evidence": []}) == "----"
    assert record_vector({"related_records": [{"identifier": "catalogue:example"}],
                          "ontology_groundings": [{"term_id": "local:example"}],
                          "evidence": [{"reference": "https://doi.org/10.1000/example",
                                        "source_license": "CC0"}]}) == "++++"
    assert record_vector({"evidence": [{"reference": "https://example.org/doi.org/10.1000/example"}]}) == "----"

ROOT = Path(__file__).resolve().parents[1]


def test_built_catalogue_keeps_profile_and_component_assets(built, tmp_path):
    root, output = built
    html = (output / "index.html").read_text()
    profile = re.search(r'<script id="content-profile"[^>]*>(.*?)</script>', html)
    assert profile and json.loads(profile.group(1)) == PROFILE
    assert all(name in html for name in ("content-panel", "content-unavailable", "content-legend"))
    assert html.count("data-content-vector=") == len(list((root / "data/assays").glob("*.yaml")))
    source = ROOT / "src/assaymech/claw_facets"
    for name in ("record-facets.js", "record-facets.css"):
        assert (source / name).read_bytes() == (output / "assets" / name).read_bytes()
    altered = tmp_path / "component"
    shutil.copytree(source, altered)
    (altered / "record-facets.js").write_text("different bytes")
    with pytest.raises(ValueError, match="differ from the pinned release"):
        verify(altered)


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    root = tmp_path_factory.mktemp("site-source")
    # A clean miniature Git source with the actual unchanged scientific corpus.
    for name in ("data", "history", "src/assaymech/schema"):
        shutil.copytree(ROOT / name, root / name)
    shutil.copyfile(ROOT / "LICENSE", root / "LICENSE")
    shutil.copyfile(ROOT / "LICENSE-DATA", root / "LICENSE-DATA")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=Site test",
                    "-c", "user.email=site-test@example.invalid", "commit", "-qm", "Fixture"],
                   check=True)
    return root, build(root)


def bytes_tree(root):
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob("*") if p.is_file()}


def test_measurement_diagram_links_each_directed_edge_to_its_evidence():
    nodes = [{"node_id": key, "label": text, "kind": "STATE"} for key, text in (
        ("output", "Recorded output"), ("left", "Left <input>"), ("right", "Right input"))]
    edges = [{"source": source, "target": "output", "edge_id": key, "relation": "CAUSES"}
             for key, source in (("from_left", "left"), ("from_right", "right"), ("parallel", "left"))]
    graph = {"nodes": nodes, "edges": edges}
    template = render_environment().get_template("causal_diagram.html")
    markup = template.render(graph=graph)
    svg = ElementTree.fromstring(markup).find("{*}div/{*}svg")
    assert svg is not None and svg.get("aria-labelledby")
    arrows = {a.get("href"): a for a in svg.findall("{*}a[@class='diagram-edge']")}
    boxes = {a.get("href"): a for a in svg.findall("{*}a[@class='diagram-node']")}
    assert set(boxes) == {"#causal-node-" + n["node_id"] for n in nodes}
    assert set(arrows) == {"#causal-edge-" + e["edge_id"] for e in edges}
    assert "&lt;input&gt;" in markup
    paths = []
    for e in edges:
        link = arrows["#causal-edge-" + e["edge_id"]]
        path = link.find("{*}path")
        assert (path.get("data-source"), path.get("data-target")) == (e["source"], e["target"])
        assert path.get("marker-end") == "url(#measurement-arrow)"
        assert link.find("{*}text").text == "Causes"
        geometry = path.get("d").replace("M", "").replace("H", "").replace("V", "").split()
        start, end = int(geometry[1]), int(geometry[3])
        for endpoint, port in [(e["source"], start), (e["target"], end)]:
            box = boxes["#causal-node-" + endpoint].find("{*}rect")
            assert int(box.get("y")) < port < int(box.get("y")) + int(box.get("height"))
        paths.append(path.get("d"))
    assert len(paths) == len(set(paths))


def test_complete_deterministic_catalogue_and_source_downloads(built):
    root, output = built
    first = bytes_tree(output)
    assert check_site(output)["records"] == len(list((root / "data/assays").glob("*.yaml")))
    manifest = json.loads((output / "site-manifest.json").read_text())
    assert len(list((output / "records").glob("*/index.html"))) == manifest["record_count"]
    for source in (root / "data/assays").glob("*.yaml"):
        assert (output / "sources" / source.name).read_bytes() == source.read_bytes()
        record = json.loads(source.read_text())
        detail = (output / "records" / source.stem / "index.html").read_text()
        assert record["id"] in detail
        for link in record.get("related_records", []):
            assert link["source_version"] in detail and link["target_locator"] in detail
        graph = record.get("causal_graph", {})
        assert detail.count('class="diagram-edge"') == len(graph.get("edges", []))
        assert detail.count('class="diagram-node"') == len(graph.get("nodes", []))
        for edge in graph.get("edges", []):
            assert f'href="#causal-edge-{edge["edge_id"]}"' in detail
            assert f'id="causal-edge-{edge["edge_id"]}"' in detail
            assert f'href="#causal-node-{edge["target"]}"' in detail
            assert edge["evidence"][0]["locator"] in detail
    build(root)
    assert bytes_tree(output) == first


def test_tree_covers_each_native_record_and_its_categories(built):
    root, output = built
    tree = (output / "tree.html").read_text()
    payload = re.search(r'<script id="tree-records" type="application/json">(.*?)</script>', tree, re.S)
    assert payload and 'href="tree.html"' in (output / "index.html").read_text()
    assert 'href="tree.html" aria-current="page"' in tree
    assert 'href="tree.html" aria-current="page"' not in (output / "index.html").read_text()
    assert 'Original AssayMech code and schemas use CC0.' in tree
    assert 'href="assets/mech-tree-LICENSE.txt"' in tree
    expected = {}
    for source in (root / "data/assays").glob("*.yaml"):
        record = json.loads(source.read_text())
        expected[record["id"]] = (
            record["name"], record["record_kind"].replace("_", " ").capitalize(),
            {c.replace("_", " ").capitalize() for c in record["categories"]},
            f"records/{source.stem}/index.html",
        )
    rows = json.loads(payload[1])
    assert len(rows) == len(expected)
    assert {row["id"] for row in rows} == expected.keys()
    for row in rows:
        assert len(row["categories"]) == len(set(row["categories"]))
        assert (row["label"], row["group"], set(row["categories"]), row["url"]) == expected[row["id"]]
        assert (output / row["url"]).is_file()


def test_wrong_address_offers_a_catalogue_link_from_any_depth(built):
    from urllib.parse import urljoin

    error = (built[1] / "404.html").read_text()
    target = re.search(r'<a href="([^"]+)">Browse the assay catalogue</a>', error)
    assert target and urljoin("https://culturebotai.github.io/AssayMech/lost/deep/", target[1]) == (
        "https://culturebotai.github.io/AssayMech/"
    )


def test_site_requires_the_tree_even_if_page_count_matches(built, tmp_path):
    site = shutil.copytree(built[1], tmp_path / "site")
    (site / "tree.html").rename(site / "unrelated.html")
    with pytest.raises(ValueError, match="complete, nonempty catalogue"):
        check_site(site)


def test_dirty_corpus_cannot_claim_committed_source(built):
    root, _ = built
    source = next((root / "data/assays").glob("*.yaml"))
    raw = source.read_bytes()
    try:
        source.write_bytes(raw + b"\n")
        with pytest.raises(ValueError, match="commit source changes"):
            build(root)
    finally:
        source.write_bytes(raw)


def test_changed_artifact_and_broken_link_fail_check(built):
    _, output = built
    index = output / "index.html"
    raw = index.read_bytes()
    try:
        index.write_bytes(raw + b'<a href="records/missing/index.html">Missing</a>')
        with pytest.raises(ValueError, match="missing or escaped"):
            check_site(output)
        index.write_bytes(raw + b"\n")
        with pytest.raises(ValueError, match="artifact changed"):
            check_site(output)
    finally:
        index.write_bytes(raw)


def test_unowned_output_is_preserved(built):
    root, output = built
    marker = output / ".site-generated"
    raw = marker.read_bytes()
    try:
        marker.unlink()
        with pytest.raises(ValueError, match="unowned"):
            build(root)
        assert (output / "index.html").is_file()
    finally:
        marker.write_bytes(raw)


@pytest.mark.parametrize("url", ["javascript:alert(1)", "data:text/html,hi", "//evil.test",
                                 "https://user:password@example.org", "https://x.test/\nfoo"])
def test_unsafe_reference_never_becomes_link(url):
    assert safe_url(url) is None
    template = render_environment().get_template("evidence.html")
    content = template.module.evidence([dict(title='<img src=x onerror="x">', claim="<script>x</script>",
                                            reference=url, locator="a&b", source_license="CC0")])
    assert "<script>" not in content and "<img" not in content and "href=" not in content
    assert "&lt;script&gt;" in content


def test_link_and_manifest_binding(built):
    _, output = built
    manifest = json.loads((output / "site-manifest.json").read_text())
    for relative, checksum in manifest["files_sha256"].items():
        assert hashlib.sha256((output / relative).read_bytes()).hexdigest() == checksum
    assert 'href="https://culturebotai.github.io/mechs/"' in (output / "index.html").read_text()


def test_pages_pr_jobs_have_no_deployment_authority():
    workflow = yaml.safe_load((ROOT / ".github/workflows/pages.yaml").read_text())
    assert workflow["permissions"] == {"contents": "read"}
    build_job = workflow["jobs"]["build-site"]
    assert "permissions" not in build_job
    assert all("configure-pages" not in step.get("uses", "") for step in build_job["steps"])
    deploy = workflow["jobs"]["deploy"]
    assert deploy["needs"] == "build-site"
    assert deploy["permissions"] == {"pages": "write", "id-token": "write"}
    assert deploy["environment"]["name"] == "github-pages"
    # Both publication-capable paths use exactly the same explicit gate.
    package = next(s for s in build_job["steps"] if "upload-pages-artifact" in s.get("uses", ""))
    assert package["with"]["path"] == "build/site"
    assert package["if"] == deploy["if"]
    for condition in (package["if"], deploy["if"]):
        assert "vars.PAGES_DEPLOYMENT_ENABLED == 'true'" in condition
        assert "github.ref == 'refs/heads/main'" in condition
        assert "github.event_name == 'push'" in condition
        assert "github.event_name == 'workflow_dispatch' && inputs.deploy" in condition


def test_deleted_record_cannot_claim_full_committed_corpus(built):
    root, output = built
    source = next((root / "data/assays").glob("*.yaml"))
    record = json.loads(source.read_text())
    removed = [source] + [root / event["history_file"] for event in record["curation_history"]]
    originals = {path: path.read_bytes() for path in removed}
    prior = bytes_tree(output)
    try:
        for path in removed:
            path.unlink()
        with pytest.raises(ValueError, match="source inventory"):
            build(root)
        assert bytes_tree(output) == prior
    finally:
        for path, raw in originals.items():
            path.write_bytes(raw)


def test_review_artifact_includes_only_the_complete_generated_site():
    workflow = yaml.safe_load((ROOT / ".github/workflows/pages.yaml").read_text())
    upload = next(step for step in workflow["jobs"]["build-site"]["steps"]
                  if step.get("uses", "").startswith("actions/upload-artifact@"))
    assert upload["with"]["path"] == "build/site"
    assert upload["with"]["include-hidden-files"] is True
    assert upload["with"]["if-no-files-found"] == "error"


def test_concept_with_method_remains_a_concept(built):
    _, output = built
    text = (output / "records/catalase-test/index.html").read_text()
    assert "Ontology assay concept." in text
    assert "does not supply a complete executable laboratory protocol" in text
    assert "Scoped operational assay." not in text
    assert "Method summary" in text and "Measurement and interpretation" in text


def test_source_licence_absence_and_cmm_scope_are_not_invented(built):
    _, output = built
    text = (output / "records/fusarium-intracellular-bi-tem-eds/index.html").read_text()
    assert "Not recorded for this source" in text
    assert "Scoped operational assay." in text
    assert "Target locator:" in text and "Scope:" in text
    assert ">VERIFIED<" not in text
    assert 'href="../../LICENSE-DATA.txt"' in text


def test_local_icon_is_linked_from_catalogue_and_nested_records(built):
    _, output = built
    assert 'href="assets/icon.svg"' in (output / "index.html").read_text()
    for path in (output / "records").glob("*/index.html"):
        assert 'href="../../assets/icon.svg"' in path.read_text()
    assert (output / "assets/icon.svg").is_file()
