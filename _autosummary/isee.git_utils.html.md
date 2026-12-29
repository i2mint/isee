# isee.git_utils

Utilities for working with git repositories.

Functions:

- tag_repo: Tag the git repository with a new tag and push it to the remote repository.

### Functions

| [`tag_repo`](#isee.git_utils.tag_repo)(tag, \*[, git_dir])   | Tag the current commit with `tag` and push the tag to `origin`.   |
|---------------------------------------------------------------------------------|-------------------------------------------------------------------|

### isee.git_utils.tag_repo(tag, `*`, git_dir='.')

Tag the current commit with `tag` and push the tag to `origin`.

Raises `subprocess.CalledProcessError` when the tag cannot be made (it names
another commit) or cannot be pushed (no write permission, no remote), so a
release job does not end green without its tag. A tag that already names the
current commit, as when a release job is run again, is pushed as it is.
