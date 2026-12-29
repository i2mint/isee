"""Tests for ``isee.git_utils.tag_repo`` and ``isee.common.git``: a git failure is an error."""

import subprocess

import pytest

from isee.common import git
from isee.git_utils import tag_repo


def _run(*args, cwd):
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    """A work tree with one commit and an ``origin`` that is a local bare repository."""
    remote = tmp_path / "remote.git"
    work = tmp_path / "work"
    _run("init", "-q", "--bare", str(remote), cwd=tmp_path)
    _run("init", "-q", str(work), cwd=tmp_path)
    for key, value in [("user.name", "Test"), ("user.email", "test@example.com")]:
        _run("config", key, value, cwd=work)
    (work / "a.txt").write_text("a")
    _run("add", "a.txt", cwd=work)
    _run("commit", "-q", "-m", "first", cwd=work)
    _run("remote", "add", "origin", str(remote), cwd=work)
    return work, remote


def _remote_tags(remote):
    out = subprocess.run(
        ["git", "tag"], cwd=remote, check=True, capture_output=True, text=True
    )
    return out.stdout.split()


def test_git_raises_on_a_failed_command(repo):
    work, _ = repo
    with pytest.raises(subprocess.CalledProcessError):
        git("rev-parse", "--verify", "no-such-ref", work_tree=str(work))


def test_tag_repo_tags_and_pushes(repo):
    work, remote = repo
    tag_repo("0.1.0", git_dir=str(work))
    assert _remote_tags(remote) == ["0.1.0"]


def test_tag_repo_fails_when_the_push_fails(repo):
    work, remote = repo
    _run("remote", "set-url", "origin", str(remote.parent / "missing.git"), cwd=work)
    with pytest.raises(subprocess.CalledProcessError):
        tag_repo("0.1.0", git_dir=str(work))


def test_tag_repo_fails_when_the_tag_names_another_commit(repo):
    work, remote = repo
    _run("tag", "0.1.0", cwd=work)
    (work / "b.txt").write_text("b")
    _run("add", "b.txt", cwd=work)
    _run("commit", "-q", "-m", "second", cwd=work)
    with pytest.raises(subprocess.CalledProcessError):
        tag_repo("0.1.0", git_dir=str(work))
    assert _remote_tags(remote) == []


def test_tag_repo_accepts_a_tag_already_on_this_commit(repo):
    """A rerun of the release job finds its tag already made: that is not a failure."""
    work, remote = repo
    tag_repo("0.1.0", git_dir=str(work))
    tag_repo("0.1.0", git_dir=str(work))
    assert _remote_tags(remote) == ["0.1.0"]
