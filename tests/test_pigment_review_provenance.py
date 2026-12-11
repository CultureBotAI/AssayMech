"""Check the pigment review's attested bytes against its first published Git tree."""

import hashlib
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REVIEW = "reviews/structured/20261211T010709Z-pigment-hplc-record/review.yaml"


def git(*args):
    return subprocess.check_output(["git", "--literal-pathspecs", *args], cwd=ROOT, timeout=60)


def regular_blob(revision, path):
    entry = git("ls-tree", "--format=%(objectmode) %(objectname)", revision, "--", path).split()
    assert len(entry) == 2 and entry[0] in {b"100644", b"100755"}, f"Missing regular file: {path}"
    return git("cat-file", "blob", entry[1].decode())


def test_pigment_review_inputs_match_first_publication():
    # A merge first publishes the bundle relative to its first parent. A squash
    # publishes it in one ordinary commit. Both snapshots survive branch deletion.
    additions = git("log", "--first-parent", "--diff-merges=first-parent", "--no-patch",
                    "--diff-filter=A", "--format=%H", "HEAD", "--", REVIEW).decode().splitlines()
    assert len(additions) == 1, "Expected one committed publication of the pigment review"
    publication = additions[0]
    raw = regular_blob(publication, REVIEW)
    assert regular_blob("HEAD", REVIEW) == raw, "Published pigment review changed"
    source = yaml.safe_load(raw)["source"]
    assert source["state"] == "working_tree"
    git("merge-base", "--is-ancestor", source["git_revision"], publication + "^1")
    for item in source["inputs"]:
        raw_input = regular_blob(publication, item["path"])
        observed = hashlib.sha256(raw_input).hexdigest()
        assert observed == item["sha256"], f"Published input digest differs: {item['path']}"
