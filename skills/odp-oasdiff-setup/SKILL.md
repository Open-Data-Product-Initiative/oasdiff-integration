---
name: odp-oasdiff-setup
description: Check whether the installed ODPI oasdiff integration is discoverable by the Open Data Products SDK.
metadata:
  version: 0.1.0
  odps-display-name: Odp oasdiff setup
  odps-status: experimental
  odps-kind: skill
  odps-scope: sdk
  odps-source-type: external
  odps-release-history: RELEASE-HISTORY.md
  odps-domains: '[]'
  odps-license: '"Apache-2.0"'
  odps-owner: '"Open Data Product Initiative"'
  odps-creators: '[]'
  odps-maintainers: '[]'
  odps-sdk: '{"package":"open-data-products","constraint":">=1.0.0.dev1","version_scheme":"pep440","evidence":null}'
  odps-plugins: '[{"id":"odp-oasdiff","required":true,"license_class":"open","store_plugin_id":"oasdiff"}]'
  odps-dependencies: '[]'
  odps-environments: '{"claude-code":{"evidence":null,"status":"untested","tested_versions":null},"codex":{"evidence":null,"status":"untested","tested_versions":null}}'
  odps-effects: '["read","local-write","network"]'
  odps-execution-paths: '["cli"]'
  odps-workflow-paths: '[]'
  odps-resources: '[]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
license: Apache-2.0
---

# Odp oasdiff setup

## Goal

Check whether the installed ODPI oasdiff integration is discoverable by the Open Data Products SDK.

## Inputs

Python environment, SDK and upstream oasdiff executable on PATH.

## Checks for Claude and Codex

**NOTE — Required: keep this section and mandatory Claude and Codex guidance:** Keep this shared guidance unchanged in every skill and workflow. Add task-specific checks after this block.

Before starting, use your normal shell to check task inputs, the output location, and required SDK and plugins. If a required SDK or plugin is missing, explain its purpose and use the verified installation instructions in this skill with the user's authorization, then recheck it and resume the original task. If installation or compatibility is unknown, stop only the affected steps and report the blocker. Do not ask for or expose credentials.

For each required commercial plugin, check whether the user already has a valid license. If not, guide them to purchase or obtain access through the verified product page. Do not purchase automatically or ask for license secrets. Optional plugins do not block unrelated tasks. For a declared Maysano store plugin, read https://plugins.maysano.com/api/plugin-index, match its `store_plugin_id` exactly, and show its `details_url`. If the index, ID or URL is unavailable, report the blocker; do not guess a link. A store listing does not establish installation compatibility or entitlement.

### Task-specific checks

Check `open-data-products --version` and the operation’s help in the selected environment. If the SDK is missing, install it with `python -m pip install open-data-products` and recheck. Check `python -m pip show odp-oasdiff`. The store ID is `oasdiff`. Follow the integration’s source installation instructions for a matching SDK revision if the distribution is missing. [Installation guide](https://github.com/Open-Data-Product-Initiative/oasdiff-integration#install-and-verify).

## Steps

Run `open-data-products oasdiff setup --json` with the Python environment selected for the SDK.
Read `ok`, `sdk_version`, `engine_available`, and `capabilities`. If `engine_available` is false, install oasdiff on PATH before comparison. A missing command usually means the
integration is installed in another environment. Install the pinned SDK revision
and the plugin together using the repository's README. Report only the capabilities
the installed version declares.

## Decisions and review

An installed extension still requires the external binary for comparisons.

## Output

Return the SDK discovery result and availability of the oasdiff executable.

## Example

When the SDK discovers the extension but oasdiff is absent, report the missing executable.
