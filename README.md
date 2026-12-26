# oasdiff integration for the Open Data Products SDK

Planned first workflow: check two OpenAPI descriptions for consumer-breaking changes. The installed plugin currently exposes setup and its setup skill.

## Install and verify

From a checkout of this repository in a Python 3.12 environment, install the SDK
revision with plugin discovery and the integration together.

```sh
python -m pip install "git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@c89a48fe0d9e4e20c2d20f2704ab520b24589eb0" .
odp-oasdiff setup --json
```

Skills are installed under `share/open-data-products/odp-oasdiff/skills/` in the
Python environment. Select the skill directory in your agent host.

## Development

Install `pytest` and run `python -m pytest -q` after installing the package.
This repository follows the Maysano reference plugin descriptor, command and
skill packaging conventions. To check a standard installed wheel with the
reference tooling, run `reference-plugin conformance --distribution odp-oasdiff --json`.
For the optional native build, run the reference checkout's
`tools/build_plugins.py` with this repository as a source argument and
`ODPI_REFERENCE_BUILD=1`. Standard source and wheel installs use public build tooling.

License: Apache-2.0.
