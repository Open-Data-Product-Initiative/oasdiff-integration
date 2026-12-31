"""Exercise breaking-change comparisons with the installed upstream engine."""

from importlib.metadata import distribution
import json
import shlex
import subprocess

import pytest


def test_installed_skill_runs_the_plugin():
    dist = distribution("odp-oasdiff")
    (skill_path,) = [
        item
        for item in dist.files
        if item.name == "SKILL.md" and item.parent.name == "odp-oasdiff-breaking"
    ]
    skill = dist.locate_file(skill_path)
    steps = skill.read_text(encoding="utf-8").split("\n## Steps\n", 1)[1].split("\n## ", 1)[0]
    example = steps.split("```sh\n", 1)[1].split("\n```", 1)[0]
    command = shlex.split(example)
    assert command[:3] == ["open-data-products", "oasdiff", "breaking"]
    result = subprocess.run(command, cwd=skill.parent, capture_output=True, text=True)

    assert result.returncode == 1, result.stderr
    report = json.loads(result.stdout)
    assert report["breaking"] is True
    assert any(
        f["id"] == "api-path-removed-without-deprecation"
        and f["operation"] == "GET"
        and f["path"] == "/orders"
        for f in report["findings"]
    )


@pytest.fixture
def baseline():
    dist = distribution("odp-oasdiff")
    (item,) = [item for item in dist.files if item.name == "base.yaml"]
    return dist.locate_file(item)


def invoke(base, revision, **kwargs):
    return subprocess.run(
        ["open-data-products", "oasdiff", "breaking", base, revision, "--json"],
        capture_output=True,
        text=True,
        **kwargs,
    )


def test_compatible_addition(baseline, tmp_path):
    proposed = tmp_path / "new version.yaml"
    proposed.write_text(
        baseline.read_text() + """
  /status:
    get:
      responses:
        '200':
          description: Status returned
""",
        encoding="utf-8",
    )
    result = invoke(baseline, proposed)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == {"breaking": False, "findings": []}


@pytest.mark.parametrize("malformed", [True, False])
def test_invalid_or_missing_spec(baseline, tmp_path, malformed):
    revision = tmp_path / "revision.yaml"
    if malformed:
        revision.write_text("openapi: [", encoding="utf-8")
    result = invoke(baseline, revision)
    assert result.returncode == 2
    assert not result.stdout
    assert json.loads(result.stderr)["error"]


def test_missing_engine(baseline, monkeypatch, tmp_path):
    from odp_oasdiff.breaking import breaking
    from odp_oasdiff.cli import setup_report

    monkeypatch.setenv("PATH", str(tmp_path))
    status = setup_report()
    assert not status["ok"] and not status["engine_available"]
    with pytest.raises(ValueError, match="PATH"):
        breaking(baseline, baseline)


def test_help_uses_sdk_root():
    result = subprocess.check_output(
        ["open-data-products", "oasdiff", "breaking", "--help"], text=True
    )
    assert "usage: open-data-products oasdiff breaking" in result


def test_modular_specs_require_explicit_reference_resolution(tmp_path):
    from odp_oasdiff.breaking import breaking

    base = tmp_path / "base.yaml"
    base.write_text(
        """openapi: 3.0.3
info: {title: Orders, version: '1.0'}
paths:
  /orders:
    $ref: './orders.yaml'
""",
        encoding="utf-8",
    )
    (tmp_path / "orders.yaml").write_text(
        """get:
  responses:
    '200':
      description: OK
""",
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        breaking(base, base)
    assert breaking(base, base, allow_external_refs=True) == {
        "breaking": False,
        "findings": [],
    }
