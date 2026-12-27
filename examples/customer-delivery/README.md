# Can the retailer keep its overnight stock import?

A warehouse supplies a retailer with stock availability by SKU. Before placing replenishment orders each night, the retailer calls `GET /inventory` and reads `sku` and `available_units`. The retailer reviews each proposed update to the API contract before accepting it for that job.

## What the provider sends

The provider sends [published.yaml](published.yaml), the OpenAPI description used by the current client, and [proposed.yaml](proposed.yaml), a candidate that moves the operation to `GET /stock-levels`. After review, the provider offers [revised.yaml](revised.yaml), which exposes the new path and retains `GET /inventory` with its existing response. Compare each candidate with the same published baseline.

## Run it as the customer

From a checkout of the integration repository, follow the [installation instructions](../../README.md#install-and-verify) in an activated Python 3.12 virtual environment. Install the [oasdiff v1.46.0 executable](https://github.com/oasdiff/oasdiff/releases/tag/v1.46.0) on your PATH. From the repository root, copy the installed workflow into your project skills directory. For Claude Code use `.claude/skills` in both commands.

```sh
mkdir -p .agents/skills
cp -R "$VIRTUAL_ENV/share/open-data-products/odp-oasdiff/skills/odp-oasdiff-breaking" .agents/skills/
```

Open the repository in your agent from that environment and ask:

> Use $odp-oasdiff-breaking in examples/customer-delivery. Compare published.yaml with proposed.yaml, using published.yaml as the baseline. Our nightly replenishment job calls GET /inventory. Which finding affects it, and should we accept this update? Then compare published.yaml with revised.yaml for the same client.

To reproduce the two checks in a terminal, start from the repository root:

```sh
cd examples/customer-delivery
open-data-products oasdiff breaking published.yaml proposed.yaml --json
open-data-products oasdiff breaking published.yaml revised.yaml --json
```

## The customer’s decision

**Hold the first update.** The first command returns exit `1`, `breaking: true` and the rule `api-path-removed-without-deprecation` for `GET /inventory`. The customer keeps its integration on the published contract and asks the provider to preserve that route. The new path alone would require a client change.

**Accept the revised contract for staging.** The second command returns exit `0`, `breaking: false` and an empty `findings` list. The existing route and response remain in the revised description. The retailer can keep its client and proceed with a staging call to verify service behavior before production.
