"""``update_pyproject_toml`` writes the ``version`` line of ``[project]``, and only that line."""

import textwrap

import pytest

from isee.file_modification_utils import update_pyproject_toml


def _bump(tmp_path, text, version="1.2.3"):
    path = tmp_path / "pyproject.toml"
    path.write_text(textwrap.dedent(text), encoding="utf-8")
    update_pyproject_toml(pkg_dir=str(tmp_path), version=version)
    return path.read_text(encoding="utf-8")


def test_double_quoted_version(tmp_path):
    out = _bump(
        tmp_path,
        """\
        [project]
        name = "p"  # the name
        version = "0.1.0"  # bumped by CI
        """,
    )
    assert out == textwrap.dedent(
        """\
        [project]
        name = "p"  # the name
        version = "1.2.3"  # bumped by CI
        """
    )


def test_single_quoted_version_does_not_touch_ruff(tmp_path):
    out = _bump(
        tmp_path,
        """\
        [project]
        name = 'p'
        version = '0.1.0'

        [tool.ruff]
        target-version = "py310"
        """,
    )
    assert "version = '1.2.3'" in out
    assert 'target-version = "py310"' in out


def test_dynamic_version_is_left_alone(tmp_path):
    text = """\
        [project]
        name = "p"
        dynamic = ["version"]

        [tool.ruff]
        target-version = "py310"
        """
    out = _bump(tmp_path, text)
    assert out == textwrap.dedent(text)


def test_version_key_of_another_table_is_not_taken(tmp_path):
    text = """\
        [project]
        name = "p"
        dynamic = ["version"]

        [tool.thing]
        version = "9.9.9"
        """
    out = _bump(tmp_path, text)
    assert out == textwrap.dedent(text)


def test_version_not_first_in_project(tmp_path):
    out = _bump(
        tmp_path,
        """\
        [build-system]
        requires = ["hatchling"]

        [project]
        name = "p"
        dependencies = [
            "a",
        ]
        version   =   "0.1.0"

        [project.urls]
        homepage = "x"
        """,
    )
    assert 'version   =   "1.2.3"' in out
    assert out.count("1.2.3") == 1


def test_project_without_a_version_fails(tmp_path):
    with pytest.raises(RuntimeError):
        _bump(
            tmp_path,
            """\
            [project]
            name = "p"

            [tool.ruff]
            target-version = "py310"
            """,
        )


def test_file_without_a_project_table_is_left_alone(tmp_path):
    """A setup.cfg project keeps a pyproject.toml for its tools only."""
    text = """\
        [build-system]
        requires = ["setuptools"]

        [tool.ruff]
        target-version = "py310"
        """
    out = _bump(tmp_path, text)
    assert out == textwrap.dedent(text)


def test_a_version_line_inside_a_string_is_not_taken_for_the_key(tmp_path):
    text = '''\
        [project]
        name = "p"
        description = """
        version = "0.0.0"
        """
        version = "0.1.0"
        '''
    with pytest.raises(RuntimeError):
        _bump(tmp_path, text)
    out = (tmp_path / "pyproject.toml").read_text(encoding="utf-8")
    assert out == textwrap.dedent(text)


def test_a_byte_order_mark_is_kept(tmp_path):
    path = tmp_path / "pyproject.toml"
    path.write_bytes(b'\xef\xbb\xbf[project]\nname = "p"\nversion = "0.1.0"\n')
    update_pyproject_toml(pkg_dir=str(tmp_path), version="1.2.3")
    assert (
        path.read_bytes() == b'\xef\xbb\xbf[project]\nname = "p"\nversion = "1.2.3"\n'
    )


def test_a_version_that_breaks_toml_is_refused(tmp_path):
    text = """\
        [project]
        name = "p"
        version = "0.1.0"
        """
    with pytest.raises(RuntimeError, match="with version"):
        _bump(tmp_path, text, version='1"2')
    out = (tmp_path / "pyproject.toml").read_text(encoding="utf-8")
    assert out == textwrap.dedent(text)
