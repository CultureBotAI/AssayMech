"""Reader-facing metadata assessed from complete, validated assay records."""

import re
from urllib.parse import unquote, urlsplit

PROFILE = {"version": 1, "features": [
    {"key": "linked-records", "short": "Link", "label": "Linked records"},
    {"key": "ontology", "short": "Ont", "label": "Ontology groundings"},
    {"key": "publications", "short": "Pub", "label": "Record evidence with publication links"},
    {"key": "licences", "short": "Lic", "label": "Record evidence with a source licence"},
]}


def publication_reference(reference: str) -> bool:
    """Match article and DOI resource paths, excluding resolver search and information pages."""
    if not isinstance(reference, str):
        return False
    try:
        url = urlsplit(reference)
        if url.scheme not in {"https", "http"} or url.username is not None or url.password is not None:
            return False
        host = url.hostname
        if url.port not in (None, 443 if url.scheme == "https" else 80):
            return False
    except ValueError:
        return False
    path = unquote(url.path)
    if host in {"doi.org", "dx.doi.org"}:
        match = re.fullmatch(r"/10\.[0-9]{4,9}/([^\s]+)", path)
        return bool(match and match[1].strip("/"))
    if host == "pubmed.ncbi.nlm.nih.gov":
        return bool(re.fullmatch(r"/[1-9][0-9]*/?", path))
    if host == "pmc.ncbi.nlm.nih.gov":
        return bool(re.fullmatch(r"/articles/PMC[1-9][0-9]*/?", path))
    if host in {"www.ncbi.nlm.nih.gov", "ncbi.nlm.nih.gov"}:
        return bool(re.fullmatch(r"/(?:pubmed/[1-9][0-9]*|pmc/articles/PMC[1-9][0-9]*)/?", path))
    return False


def record_vector(record):
    """Assess complete records after repository validation; invalid sources fail the build."""
    evidence = record.get("evidence", [])
    marked = {
        "linked-records": bool(record.get("related_records")),
        "ontology": bool(record.get("ontology_groundings")),
        "publications": any(publication_reference(item["reference"]) for item in evidence),
        "licences": any((item.get("source_license") or "").strip() for item in evidence),
    }
    return "".join("+" if marked[feature["key"]] else "-" for feature in PROFILE["features"])
