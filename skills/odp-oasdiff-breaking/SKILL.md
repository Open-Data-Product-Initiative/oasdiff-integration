---
name: odp-oasdiff-breaking
description: Compare two local OpenAPI descriptions with the SDK oasdiff extension and explain breaking changes
  to API consumers.
metadata:
  version: 0.1.0
  odps-display-name: Odp oasdiff breaking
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
  odps-effects: '["read","network"]'
  odps-execution-paths: '["cli"]'
  odps-workflow-paths: '[]'
  odps-resources: '["assets/base.yaml","assets/revision.yaml"]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
license: Apache-2.0
---

# Odp oasdiff breaking

## Goal

Compare two local OpenAPI descriptions with the SDK oasdiff extension and explain breaking changes to API consumers.

## Inputs

Published OpenAPI baseline and proposed revision, in that order.

## Checks for Claude and Codex

**NOTE — Required: keep this section and mandatory Claude and Codex guidance:** Keep this shared guidance unchanged in every skill and workflow. Add task-specific checks after this block.

Before starting, use your normal shell to check task inputs, the output location, and required SDK and plugins. If a required SDK or plugin is missing, explain its purpose and use the verified installation instructions in this skill with the user's authorization, then recheck it and resume the original task. If installation or compatibility is unknown, stop only the affected steps and report the blocker. Do not ask for or expose credentials.

For each required commercial plugin, check whether the user already has a valid license through the documented local check or existing account. If access is missing, explain which capability requires it and suggest checking with their organization’s license administrator. Never request license secrets. Optional plugins do not block unrelated tasks. For a declared Maysano plugin, match its `store_plugin_id` exactly in https://plugins.maysano.com/api/plugin-index. For setup or access information, use only the matching `codex_info_url` from the index. If the index, ID or information URL is unavailable, report that the information link is unavailable and continue any supported local work. Do not guess a link. A listing does not establish compatibility or entitlement.

If the user wants to buy a required commercial license, show the verified `details_url` for that exact plugin in the Maysano store. Let the user complete the purchase there. Never submit an order or request payment details.

### Task-specific checks

Check `oasdiff --version` first. If the engine is missing, obtain the archive for this OS and architecture from the [upstream v1.46.0 release](https://github.com/oasdiff/oasdiff/releases/tag/v1.46.0), verify it against the published checksums, and put the extracted executable on the project’s PATH. Recheck its version.

Use the project’s Python 3.12 environment. Check `open-data-products oasdiff setup --json` first. If a dependency is missing, install it with permission:

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-oasdiff @ git+https://github.com/Open-Data-Product-Initiative/oasdiff-integration.git@29eb308abbc707c71000dd6a8e52c01361e57d7d"
```

Recheck `open-data-products --version`, `python -m pip check`, and `open-data-products oasdiff setup --json` in the same environment before resuming.

Check `python -m pip show odp-oasdiff`. The store ID is `oasdiff`. [Installation guide](https://github.com/Open-Data-Product-Initiative/oasdiff-integration#install-and-verify).

## Steps

Use the published specification as the baseline and the proposed specification
as the revision. For a user's files, call the installed plugin with those paths
in that order. Describe each reported change using its rule, affected operation
and path when present. If the inputs reference other documents, the
`--allow-external-refs` option enables file and URL resolution when intended.

For a request to try the example, run this command from the skill directory:

```sh
open-data-products oasdiff breaking assets/base.yaml assets/revision.yaml --json
```

The example removes `GET /orders`. Expect exit 1 and a finding with rule
`api-path-removed-without-deprecation`. Exit 0 means no error-level changes
were found. Review warning findings if present. Exit 2 means the comparison
failed; report the error before drawing a compatibility conclusion.

## Decisions and review

Review external reference resolution separately when needed.

## Output

Return the comparison status, rule IDs and affected operations and paths.

## Example

The bundled base.yaml and revision.yaml remove GET /orders and produce exit 1.
