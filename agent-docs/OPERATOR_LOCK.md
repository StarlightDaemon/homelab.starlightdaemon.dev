# Operator Lock

This repository contains the live standalone site for `homelab.starlightdaemon.dev`.

## Rule

Do not change the main site runtime unless the operator explicitly says to.

Locked runtime scope:

- `docs/index.html`
- `docs/css/homelab.css`
- `docs/js/homelab.js`
- `docs/assets/`

## Default Work Location

Keep the operational inventory in private storage outside the repository. The `network-map/` directory is public on GitHub and holds drafts made from material the operator has approved for public disclosure. See the [public-data boundary](../SECURITY.md).

## Integration Rule

Do not merge separate network-map work into the live site until the operator explicitly requests integration.
