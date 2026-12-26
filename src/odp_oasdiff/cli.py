"""Command-line interface for the oasdiff integration."""

import argparse
from importlib.metadata import version
import json

from open_data_products import discover_plugins

PLUGIN_ID = "odp-oasdiff"


def setup_report():
    """Check whether the SDK recognizes the installed plugin descriptor."""
    plugin = next((item for item in discover_plugins() if item["id"] == PLUGIN_ID), {})
    return {
        "plugin": PLUGIN_ID,
        "ok": plugin.get("status") == "declared",
        "sdk_version": version("open-data-products"),
        "capabilities": [item["id"] for item in plugin.get("capabilities", [])],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(prog=PLUGIN_ID)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("setup", help="Check installed SDK discovery")
    setup.add_argument("--json", action="store_true", help="Emit JSON (default)")
    args = parser.parse_args(argv)
    report = setup_report()
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 2
