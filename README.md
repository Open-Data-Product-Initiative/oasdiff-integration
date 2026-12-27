# oasdiff integration for the Open Data Products SDK

This free SDK extension checks a proposed OpenAPI description against its published baseline using the local oasdiff executable.

## Use the skill

Enable [`odp-oasdiff-breaking`](skills/odp-oasdiff-breaking/SKILL.md) in your agent host and ask:

> Use $odp-oasdiff-breaking to compare published.yaml with proposed.yaml. Which changes would break API consumers?

The skill calls `open-data-products oasdiff breaking` with your files and explains
the plugin's result. To try the bundled data, ask the skill to run its example.

Try the [warehouse stock API delivery case](examples/customer-delivery/README.md) to run the customer’s checks on the first and revised deliveries.

## Install and verify

Install the [upstream oasdiff CLI v1.46.0](https://github.com/oasdiff/oasdiff/releases/tag/v1.46.0) and make its executable available on `PATH`.

From a checkout of this repository in a Python 3.12 environment, install the SDK
revision with plugin discovery and the integration together.

```sh
python -m pip install "git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" .
open-data-products oasdiff setup --json
```

Skills are installed under `share/open-data-products/odp-oasdiff/skills/` in the
Python environment. Select the skill directory in your agent host.

The setup report checks that the SDK discovers the extension and that the
upstream executable is on `PATH`.

## Reading the result

The comparison accepts two self-contained local OpenAPI files, including
internal references. For a modular specification, `--allow-external-refs` lets
oasdiff resolve referenced files or URLs. Exit 0 means no error-level changes, exit 1 means at
least one breaking change, and exit 2 means an input or engine error.
The JSON report retains upstream rule IDs, numeric severity, descriptions,
and affected operations and paths where provided. A warning can therefore
appear alongside `"breaking": false`. The sample revision removes `GET /orders`.

## Development

Install `pytest` and run `python -m pytest -q` after installing the package.
This repository follows the Maysano reference plugin descriptor, command and
skill packaging conventions. To check a standard installed wheel with the
reference tooling, run `reference-plugin conformance --distribution odp-oasdiff --json`.
For the optional native build, run the reference checkout's
`tools/build_plugins.py` with this repository as a source argument and
`ODPI_REFERENCE_BUILD=1`. Standard source and wheel installs use public build tooling.

License: Apache-2.0.
