"""Reader-facing metadata assessed from complete, validated assay records."""

from urllib.parse import urlsplit

PROFILE = {"version": 1, "features": [
    {"key": "linked-records", "short": "Link", "label": "Linked records"},
    {"key": "ontology", "short": "Ont", "label": "Ontology groundings"},
    {"key": "publications", "short": "Pub", "label": "Record evidence with publication links"},
    {"key": "licences", "short": "Lic", "label": "Record evidence with a source licence"},
]}


def record_vector(record):
    evidence = record.get("evidence", [])
    urls = (urlsplit(item["reference"]) for item in evidence)
    publications = any(
        url.scheme in {"http", "https"} and url.path.strip("/")
        and url.hostname in {"doi.org", "pubmed.ncbi.nlm.nih.gov", "pmc.ncbi.nlm.nih.gov"}
        for url in urls
    )
    marked = {
        "linked-records": bool(record.get("related_records")),
        "ontology": bool(record.get("ontology_groundings")),
        "publications": publications,
        "licences": any(item.get("source_license") for item in evidence),
    }
    return "".join("+" if marked[feature["key"]] else "-" for feature in PROFILE["features"])
