"""Exercise the installed command, SDK discovery, and skill files."""

from importlib.metadata import distribution
import json
from pathlib import Path
import subprocess

from open_data_products import discover_plugins


def test_installed_plugin():
    (plugin,) = [
        record for record in discover_plugins() if record["id"] == "odp-oasdiff"
    ]
    assert plugin["status"] == "declared"
    assert plugin["licensing"] == {"kind": "open"}
    assert all(cap["access"] == "open" for cap in plugin["capabilities"])
    output = subprocess.check_output(
        ["open-data-products", "oasdiff", "setup", "--json"], text=True
    )
    report = json.loads(output)
    assert report["ok"]
    assert report["capabilities"] == [cap["id"] for cap in plugin["capabilities"]]


def test_bundled_skills():
    dist = distribution("odp-oasdiff")
    installed = {
        path.parent.name: path for path in dist.files if path.name == "SKILL.md"
    }
    sources = Path(__file__).resolve().parents[1].joinpath("skills")
    assert set(installed) == {skill.parent.name for skill in sources.glob("*/SKILL.md")}
    for name, relative in installed.items():
        assert (
            dist.locate_file(relative).read_bytes()
            == (sources / name / "SKILL.md").read_bytes()
        )
