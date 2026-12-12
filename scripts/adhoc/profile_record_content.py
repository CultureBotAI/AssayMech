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
        if location.port not in (None, {"http": 80, "https": 443}[location.scheme]):
            return False
        path = unquote(location.path)
        resource = (location.hostname or "") + path
        if location.hostname in {"doi.org", "dx.doi.org"} and not path.lstrip("/").partition("/")[2].strip("/"):
            return False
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
            "licences": any((item.get("source_license") or "").strip() for item in evidence),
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
    legend = page.locator(".content-legend")
    legend.locator("summary").focus()
    page.keyboard.press("Enter")
    assert legend.evaluate("element => element.open")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    for summary in (panel.locator("summary"), legend.locator("summary")):
        assert summary.bounding_box()["height"] >= 44
    initial = rows.evaluate_all("""rows => rows.map(row => ({
      id: row.querySelector('small').textContent, vector: row.dataset.contentVector,
      cells: [...row.querySelectorAll('[data-feature]')].map(cell => [cell.dataset.feature,cell.dataset.state]),
      text: row.querySelector('[role=img]').getAttribute('aria-label')
    }))""")
    expected = {key: "".join("+" if flags[k] else "-" for k in keys) for key, flags in source.items()}
    assert {row["id"]: row["vector"] for row in initial} == expected
    detail = page.context.browser.new_page()
    for row in rows.all():
        identifier = row.locator("small").inner_text()
        detail.goto(row.locator("th a").evaluate("a => a.href"))
        links = detail.locator('section[aria-labelledby="relationships"] article a[href^="https://"]')
        assert bool(links.count()) == source[identifier]["linked-records"], identifier
    detail.close()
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
    assert panel.evaluate("element => element.open")
    categories = rows.evaluate_all("""rows => Object.fromEntries(rows.map(row =>
      [row.querySelector('small').textContent, row.dataset.categories.split('|')]))""")
    category = categories[combined[0]][0]
    page.locator("#category").select_option(category)
    verify([rid for rid in combined if category in categories[rid]])
    kinds = rows.evaluate_all("""rows => Object.fromEntries(rows.map(row =>
      [row.querySelector('small').textContent, row.dataset.kind]))""")
    kind = kinds[combined[0]]
    page.locator("#kind").select_option(kind)
    verify([rid for rid in combined if category in categories[rid] and kinds[rid] == kind])
    page.locator("#kind").select_option("")
    page.locator("#category").select_option("")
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
    for key in keys:
        control = selections[keys.index(key)]
        for state in ("present", "missing"):
            control.select_option(state)
            page.locator("[data-record]:visible th a").first.click()
            if key == "publications":
                links = page.locator('section[aria-labelledby="record-evidence"] a[href]')
                present = any(identified_article(href) for href in links.evaluate_all(
                    "links => links.map(a => a.href)"))
            elif key == "ontology":
                present = bool(page.locator('section[aria-labelledby="groundings"] article a[href]').count())
            elif key == "licences":
                lines = page.locator('section[aria-labelledby="record-evidence"] li p').all_inner_texts()
                present = any(text.split("Source licence:", 1)[1].strip() not in ("", "Not recorded for this source")
                              for text in lines if "Source licence:" in text)
            else:
                present = bool(page.locator('section[aria-labelledby="relationships"] article a[href]').count())
            assert present == (state == "present"), key
            page.go_back()
        control.select_option("")
    page.goto(url + f"?content-{keys[0]}=unassessed")
    verify([])
    assert page.locator("[data-content-filter]").first.input_value() == "unassessed"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


def exercise_degraded(browser, url, rows, keys):
    first = next(iter(rows))
    for failure in ("missing asset", "incompatible component", "history unavailable"):
        page = browser.new_page()
        if failure == "missing asset":
            page.route("**/record-facets.js", lambda route: route.abort())
        elif failure == "incompatible component":
            page.route("**/record-facets.js", lambda route: route.fulfill(
                content_type="application/javascript",
                body="window.MechContentFacets={create(){throw Error('version mismatch')}};"))
        else:
            page.add_init_script("history.replaceState = () => { throw new DOMException('unavailable', 'SecurityError'); };")
        page.goto(url + "?content-" + keys[0] + "=unassessed")
        assert page.locator("#controls").is_visible()
        disabled = failure != "history unavailable"
        assert page.locator("#content-unavailable").is_visible() == disabled
        assert page.locator(".content-panel").is_visible() != disabled
        if disabled:
            assert page.locator("[data-record]:visible").count() == len(rows)
        else:
            assert page.locator("[data-record]:visible").count() == 0
            page.locator("[data-content-filter]").first.select_option("")
        page.locator("#query").fill(first)
        assert page.locator("[data-record]:visible small").all_text_contents() == [first]
        page.locator("#query").fill("no-matching-record-fixture")
        assert page.locator("#no-results").is_visible()
        page.get_by_role("button", name="Reset filters").click()
        assert page.locator("[data-record]:visible").count() == len(rows)
        if disabled:
            assert "content-" not in page.url
        page.close()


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
                exercise_degraded(browser, url, rows, keys)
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
