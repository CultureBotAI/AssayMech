"""Verify the historical pigment inputs and the later published review."""

import hashlib
import json
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
REVIEW = "reviews/structured/20261211T010709Z-pigment-hplc-record/review.yaml"


def git(root, *args):
    return subprocess.check_output(["git", "--literal-pathspecs", *args], cwd=root, timeout=60)


def regular_blob(root, revision, path):
    entry = git(root, "ls-tree", "--format=%(objectmode) %(objectname)", revision, "--", path).split()
    assert len(entry) == 2 and entry[0] in {b"100644", b"100755"}, f"Missing regular file: {path}"
    return git(root, "cat-file", "blob", entry[1].decode())


def publications(root):
    additions = git(root, "log", "--full-history", "--diff-merges=separate", "--no-renames",
                    "--no-patch", "--diff-filter=A", "--format=%H", "HEAD", "--", REVIEW)
    origins = set()
    for commit in set(additions.decode().splitlines()):
        # A merge can show an addition relative to one parent while inheriting
        # the review from another. Read its actual, unfiltered parents.
        parents = git(root, "rev-parse", commit + "^@").decode().splitlines()
        if not any(git(root, "ls-tree", parent, "--", REVIEW) for parent in parents):
            origins.add(commit)
    assert origins, "Missing committed publication of the pigment review"
    # An original and its squash may both be reachable. A deletion followed by
    # republication on the same lineage would instead rewrite the review history.
    independent = git(root, "merge-base", "--independent", *sorted(origins)).decode().splitlines()
    assert set(independent) == origins, "Pigment review was removed and republished"
    return origins


def verify_pigment_review(root):
    current = regular_blob(root, "HEAD", REVIEW)
    source = yaml.safe_load(current)["source"]
    assert source["state"] == "working_tree"
    for publication in publications(root):
        assert regular_blob(root, publication, REVIEW) == current, "Published pigment review changed"
        git(root, "merge-base", "--is-ancestor", source["git_revision"], publication)
        for item in source["inputs"]:
            raw = regular_blob(root, publication, item["path"])
            assert hashlib.sha256(raw).hexdigest() == item["sha256"], (
                f"Published input digest differs: {item['path']}"
            )


def test_pigment_review_inputs_match_first_publication():
    verify_pigment_review(ROOT)


def archived_input(root, relative):
    stored = regular_blob(root, "HEAD", relative)
    path = root / relative
    assert not path.is_symlink(), f"Historical pigment input is a symlink: {relative}"
    assert path.read_bytes() == stored, f"Historical pigment checkout differs: {relative}"
    return stored


def test_pr15_pigment_versions_match_review_and_correction():
    archive = "reviews/evidence/pr15-pigment"
    versions = [
        ("reviewed-input.json", "21fcd3de9596ee245e57e2e66e7c67ee5bad4c2dce6fe2ed80c26a1e74fca804"),
        ("corrected-output.json", "ba22a708fe991654696bdd52ce72416ed888d646374fb17ed6f84d48fc5f5cc8"),
    ]
    # The first digest comes from the original review, the second from its correction commit.
    # PR #34 published a subsequent revision of this same record and its native history.
    landed = "1ae135bb23f488d782409e38dc9ec564a8e1c620"
    record_path = "data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml"
    published = json.loads(regular_blob(ROOT, landed, record_path))
    for filename, expected in versions:
        relative = f"{archive}/{filename}"
        raw = archived_input(ROOT, relative)
        assert hashlib.sha256(raw).hexdigest() == expected, f"Historical pigment input differs: {filename}"
        crlf_checkout = git(ROOT, "-c", "core.autocrlf=true", "cat-file",
                            "--filters", f"--path={relative}", f"HEAD:{relative}")
        assert crlf_checkout == raw, f"Git checkout changes the historical bytes: {filename}"
        record = json.loads(raw)
        assert record["id"] == published["id"]
        history = record["curation_history"]
        assert history == published["curation_history"][:len(history)]


def test_archived_input_rejects_a_committed_symlink(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    external = tmp_path / "external"
    external.write_bytes(b"historical input\n")
    (repo / "record.json").symlink_to(external)
    git(repo, "add", "record.json")
    git(repo, "-c", "user.name=Test reviewer", "-c", "user.email=reviewer@example.invalid",
        "commit", "-qm", "Archive symlink fixture")
    with pytest.raises(AssertionError, match="Missing regular file: record.json"):
        archived_input(repo, "record.json")


@pytest.fixture
def published_review(tmp_path):
    git(tmp_path, "init", "-q", "-b", "main")
    git(tmp_path, "config", "user.name", "Test reviewer")
    git(tmp_path, "config", "user.email", "reviewer@example.invalid")
    evidence = tmp_path / "input.txt"
    evidence.write_bytes(b"reviewed bytes\n")
    git(tmp_path, "add", "input.txt")
    git(tmp_path, "commit", "-qm", "Initial evidence")
    base = git(tmp_path, "rev-parse", "HEAD").decode().strip()
    git(tmp_path, "branch", "topic", base)
    review = tmp_path / REVIEW
    review.parent.mkdir(parents=True)
    review.write_text(yaml.safe_dump({"source": {
        "state": "working_tree", "git_revision": base,
        "inputs": [{"path": evidence.name, "sha256": hashlib.sha256(evidence.read_bytes()).hexdigest()}],
    }}))
    git(tmp_path, "add", REVIEW)
    git(tmp_path, "commit", "-qm", "Publish review on main")
    return tmp_path


def test_existing_topic_can_merge_a_published_review(published_review):
    root = published_review
    git(root, "switch", "topic")
    (root / "input.txt").write_bytes(b"independent topic edit\n")
    git(root, "commit", "-qam", "Edit input on existing topic")
    git(root, "merge", "--no-ff", "main", "-m", "Bring main into topic")
    verify_pigment_review(root)


@pytest.mark.parametrize("alter_input", [False, True])
def test_original_and_squash_publications_are_both_verified(published_review, alter_input):
    root = published_review
    git(root, "switch", "topic")
    if alter_input:
        (root / "input.txt").write_bytes(b"mismatched at publication\n")
    git(root, "commit", "-qam", "Topic work before publication", "--allow-empty")
    git(root, "cherry-pick", "main")
    git(root, "switch", "main")
    git(root, "merge", "--no-ff", "topic", "-m", "Join histories with independent publications")
    if alter_input:
        with pytest.raises(AssertionError, match="Published input digest differs: input.txt"):
            verify_pigment_review(root)
    else:
        verify_pigment_review(root)


def test_deletion_and_republication_are_rejected(published_review):
    root = published_review
    git(root, "rm", REVIEW)
    git(root, "commit", "-qm", "Remove review")
    git(root, "restore", "--source=HEAD^", "--staged", "--worktree", "--", REVIEW)
    git(root, "commit", "-qm", "Restore review")
    with pytest.raises(AssertionError, match="removed and republished"):
        verify_pigment_review(root)
