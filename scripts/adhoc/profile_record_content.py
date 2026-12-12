"""Profile record metadata and exercise its browser facets (fleet record-content rollout, 2026-12-12).

Input: source YAML directory and optional --site pointing to generated Pages.
Output: independent full-corpus counts and desktop/mobile browser acceptance.
"""

import argparse
import re
import threading
from collections import Counter
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


def identified_article(reference):
    try:
        location = urlsplit(reference)
        if location.scheme not in ("http", "https") or "@" in location.netloc:
            return False
        resource = (location.hostname or "") + unquote(location.path)
    except ValueError:
        return False
    patterns = (
        r"(?:dx\.)?doi\.org/10\.[0-9]{4,9}/\S+",
        r"pubmed\.ncbi\.nlm\.nih\.gov/[1-9][0-9]*/?",
        r"pmc\.ncbi\.nlm\.nih\.gov/articles/PMC[1-9][0-9]*/?",
        r"(?:www\.)?ncbi\.nlm\.nih\.gov/(?:pubmed/[1-9][0-9]*|pmc/articles/PMC[1-9][0-9]*)/?",
    )
    return any(re.fullmatch(pattern, resource) for pattern in patterns)


def source_features(directory):
    rows = {}
    for path in sorted(directory.glob("*.yaml")):
        record = yaml.safe_load(path.read_text())
        identifier = record["id"]
        if identifier in rows:
            raise ValueError(f"duplicate record identifier: {identifier}")
        evidence = record.get("evidence", [])
        links = [item["reference"] for item in evidence]
        rows[identifier] = {
            "linked-records": bool(record.get("related_records")),
            "ontology": bool(record.get("ontology_groundings")),
            "gaps": bool(record.get("research_gaps")),
            "record-evidence": bool(evidence),
            "licences": any(item.get("source_license") for item in evidence),
            "publications": any(identified_article(link) for link in links),
        }
    if not rows:
        raise ValueError("no source records")
    return rows


def exercise(page, url, source, keys):
    page.goto(url + "?context=pilot#catalogue-title")
    rows = page.locator("[data-record]")
    panel = page.locator(".content-panel")
    panel.locator("summary").focus()
    page.keyboard.press("Enter")
    assert panel.evaluate("element => element.open")
    initial = rows.evaluate_all("""rows => rows.map(row => ({
      id: row.querySelector('small').textContent, vector: row.dataset.contentVector,
      cells: [...row.querySelectorAll('[data-feature]')].map(cell => [cell.dataset.feature,cell.dataset.state]),
      text: row.querySelector('[role=img]').getAttribute('aria-label')
    }))""")
    expected = {key: "".join("+" if flags[k] else "-" for k in keys) for key, flags in source.items()}
    assert {row["id"]: row["vector"] for row in initial} == expected
    states = {"+": "present", "-": "missing"}
    for row in initial:
        assert row["cells"] == [[key, states[code]] for key, code in zip(keys, row["vector"])]
        assert len(row["text"].split(". ")) == len(keys)
    selections = [panel.locator(f'[data-content-filter="{key}"]') for key in keys]

    def verify(want):
        ids = page.locator("[data-record]:visible small").all_text_contents()
        assert set(ids) == set(want) and len(ids) == len(want)
        assert page.locator("#result-count").inner_text() == f"Showing {len(want)} of {len(source)} records."
        assert page.locator("#no-results").is_visible() == (len(want) == 0)

    for i, control in enumerate(selections):
        for mark, state in states.items():
            matching = [rid for rid, vector in expected.items() if vector[i] == mark]
            assert control.locator(f'option[value="{state}"]').inner_text().endswith(f"({len(matching)})")
            control.select_option(state)
            verify(matching)
        control.select_option("")
    i, j = next((i, j) for i in range(len(keys)) for j in range(len(keys)) if i != j
                and any(vector[i] == "+" and vector[j] == "-" for vector in expected.values()))
    selections[i].select_option("present")
    selections[j].select_option("missing")
    combined = [rid for rid, vector in expected.items() if vector[i] == "+" and vector[j] == "-"]
    verify(combined)
    assert "context=pilot" in page.url and page.url.endswith("#catalogue-title")
    page.reload()
    verify(combined)
    picked = combined[0]
    page.locator("#query").fill(picked)
    verify([picked])
    page.locator("[data-record]:visible th a").first.click()
    assert page.locator("main h1").inner_text()
    page.go_back()
    verify([picked])
    page.locator("#query").fill("<no exact match>")
    verify([])
    page.get_by_role("button", name="Reset filters").click()
    verify(expected)
    assert page.locator("#query").evaluate("el => el === document.activeElement")
    assert "context=pilot" in page.url and "content-" not in page.url
    # The record-linked flag is justified by the actual linked articles in both templates.
    for state, has_links in (("present", True), ("missing", False)):
        selections[keys.index("linked-records")].select_option(state)
        page.locator("[data-record]:visible th a").first.click()
        found = page.locator('section[aria-labelledby="relationships"] article a[href]').count()
        assert bool(found) == has_links
        page.go_back()
    page.goto(url + f"?content-{keys[0]}=unassessed")
    verify([])
    assert page.locator("[data-content-filter]").first.input_value() == "unassessed"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


def browser_check(directory, rows, keys):
    from playwright.sync_api import sync_playwright

    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(directory))) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        url = f"http://127.0.0.1:{server.server_port}/index.html"
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(channel="chrome")
                for width in (1280, 320):
                    page = browser.new_page(viewport={"width": width, "height": 800})
                    errors = []
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    exercise(page, url, rows, keys)
                    assert not errors, errors
                    page.close()
                    print(f"{width}px: states, compound filters, URL, navigation, keyboard and details verified")
                offline = browser.new_page(java_script_enabled=False)
                offline.goto(url)
                assert offline.locator("[data-record] [role=img]").count() == len(rows)
                assert offline.locator("[data-record] th a[href]").count() == len(rows)
                assert not offline.locator("#controls").is_visible()
                offline.close()
                browser.close()
        finally:
            server.shutdown()
            thread.join()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path)
    parser.add_argument("--site", type=Path)
    args = parser.parse_args()
    rows = source_features(args.records)
    print(f"{len(rows)} distinct records")
    counts = Counter()
    for flags in rows.values():
        counts.update(flags)
    for key, count in counts.items():
        print(f"{key}: {count} recorded, {len(rows) - count} not recorded")
    if args.site:
        browser_check(args.site, rows, ("linked-records", "ontology", "publications", "licences"))


if __name__ == "__main__":
    main()
