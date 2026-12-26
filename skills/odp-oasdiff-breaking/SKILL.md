---
name: odp-oasdiff-breaking
description: Compare two local OpenAPI descriptions with the SDK oasdiff extension and explain breaking changes to API consumers.
---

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
