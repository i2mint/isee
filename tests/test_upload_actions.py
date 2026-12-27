"""Every action that uploads to PyPI first asks whether this repository may release."""

from pathlib import Path

import pytest
import yaml

ACTIONS = Path(__file__).parent.parent / "actions"


def _uploads(step):
    run = str(step.get("run"))
    return "twine-upload-checked.sh" in run or "twine upload" in run


def _steps(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))["runs"]["steps"]


UPLOADERS = [
    path.parent.name
    for path in sorted(ACTIONS.glob("*/action.yml"))
    if any(map(_uploads, _steps(path)))
]


def test_the_uploaders_are_found():
    assert UPLOADERS == ["publish", "publish-job", "pypi-upload"]


@pytest.mark.parametrize("action", UPLOADERS)
def test_an_uploader_asks_first(action):
    steps = _steps(ACTIONS / action / "action.yml")
    (asked,) = [
        i
        for i, step in enumerate(steps)
        if step.get("uses") == "i2mint/wads/actions/may-release@master"
    ]
    assert not {"if", "continue-on-error"} & set(steps[asked])
    for i, step in enumerate(steps):
        if _uploads(step):
            assert i > asked and "if" not in step
