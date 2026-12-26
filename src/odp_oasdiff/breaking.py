"""Compare two local OpenAPI descriptions using the installed oasdiff CLI."""

import json
from pathlib import Path
import subprocess


def breaking(
    base: str | Path, revision: str | Path, *, allow_external_refs: bool = False
) -> dict:
    """Return compatibility findings for the revision relative to the baseline."""
    paths = []
    for label, path in (("baseline", base), ("revision", revision)):
        file = Path(path)
        if not file.is_file():
            raise ValueError(f"Expected an existing local {label} OpenAPI file: {path}")
        paths.append(str(file.resolve()))
    try:
        result = subprocess.run(
            [
                "oasdiff",
                "breaking",
                "--format",
                "json",
                "--fail-on",
                "ERR",
                f"--allow-external-refs={str(allow_external_refs).lower()}",
                "--open=false",
                "--",
                *paths,
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
    except FileNotFoundError as exc:
        raise ValueError(
            "Install the oasdiff CLI and put its executable on PATH."
        ) from exc

    # The engine also uses exit 1 for input errors. Only a findings array
    # is a completed comparison; stderr alone is not a breaking change.
    try:
        findings = json.loads(result.stdout)
    except json.JSONDecodeError:
        findings = None
    if (
        result.returncode not in (0, 1)
        or not isinstance(findings, list)
        or (result.returncode == 1 and not findings)
        or any(not isinstance(f, dict) or "id" not in f for f in findings)
    ):
        raise ValueError(
            result.stderr.strip() or "oasdiff did not return a findings array"
        )
    fields = ("id", "level", "text", "operation", "operationId", "path", "section")
    return {
        "breaking": result.returncode == 1,
        "findings": [{key: f[key] for key in fields if key in f} for f in findings],
    }
