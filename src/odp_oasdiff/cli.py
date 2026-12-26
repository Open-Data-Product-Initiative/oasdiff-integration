"""Command-line interface for the oasdiff integration."""

import argparse
from importlib.metadata import version
import json
import shutil
import sys

from open_data_products import discover_plugins

from .breaking import breaking

PLUGIN_ID = "odp-oasdiff"


def setup_report():
    """Check whether the SDK recognizes the installed plugin descriptor."""
    plugin = next((item for item in discover_plugins() if item["id"] == PLUGIN_ID), {})
    engine_available = shutil.which("oasdiff") is not None
    return {
        "plugin": PLUGIN_ID,
        "ok": plugin.get("status") == "declared" and engine_available,
        "engine_available": engine_available,
        "sdk_version": version("open-data-products"),
        "capabilities": [item["id"] for item in plugin.get("capabilities", [])],
    }


def main(argv=None, *, prog=PLUGIN_ID):
    parser = argparse.ArgumentParser(prog=prog)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("setup", help="Check installed SDK discovery")
    setup.add_argument("--json", action="store_true", help="Emit JSON (default)")
    compare = commands.add_parser(
        "breaking", help="Compare two local OpenAPI descriptions"
    )
    compare.add_argument("base", help="Published OpenAPI description")
    compare.add_argument("revision", help="Proposed OpenAPI description")
    compare.add_argument(
        "--allow-external-refs",
        action="store_true",
        help="Allow oasdiff to resolve references to other files or URLs",
    )
    compare.add_argument("--json", action="store_true", help="Emit JSON (default)")
    args = parser.parse_args(argv)
    if args.command == "breaking":
        try:
            report = breaking(
                args.base, args.revision, allow_external_refs=args.allow_external_refs
            )
        except (ValueError, OSError) as exc:
            print(json.dumps({"error": str(exc)}), file=sys.stderr)
            return 2
        print(json.dumps(report, indent=2))
        return 1 if report["breaking"] else 0
    report = setup_report()
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 2
