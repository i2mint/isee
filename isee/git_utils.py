"""
Utilities for working with git repositories.

Functions:
- tag_repo: Tag the git repository with a new tag and push it to the remote repository.

"""

import subprocess

from isee.common import git


def tag_repo(tag: str, *, git_dir: str = "."):
    """Tag the current commit with ``tag`` and push the tag to ``origin``.

    Raises ``subprocess.CalledProcessError`` when the tag cannot be made (it names
    another commit) or cannot be pushed (no write permission, no remote), so a
    release job does not end green without its tag. A tag that already names the
    current commit, as when a release job is run again, is pushed as it is.
    """
    if _commit_of(f"refs/tags/{tag}", git_dir) != _commit_of("HEAD", git_dir):
        git("tag", tag, work_tree=git_dir)
    git("push", "origin", f"refs/tags/{tag}", work_tree=git_dir)


def _commit_of(ref: str, git_dir: str):
    """The commit ``ref`` points to, or None when there is no such ref."""
    try:
        return git(
            "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}", work_tree=git_dir
        )
    except subprocess.CalledProcessError:
        return None
