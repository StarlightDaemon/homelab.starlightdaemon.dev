# Startup Note

> Historical note. Start with the [current repository instructions](../AGENTS.md) for claims, operator approval and publication rules.

## Purpose

This repository has been moved into its own workspace and is being kept quick to recover and redeploy.

The goal is to keep `homelab.starlightdaemon.dev` self-contained so a future agent can clone it, verify it, and get it serving again with minimal rediscovery.

## Where Things Live

- Standalone homelab repo: `<repo-root>`
- Main site repo: `<StarlightDaemonDev-repo-root>`
- Parent-site homepage card link: `<StarlightDaemonDev-repo-root>/index.html`
- Legacy redirect entrypoint: `<StarlightDaemonDev-repo-root>/homelab.html`

## What Was Done

- Confirmed the homelab site is a standalone Git repo with its own `.git`.
- Verified runtime site files live inside this repo, published from `docs/`:
  - `docs/index.html`
  - `docs/css/homelab.css`
  - `docs/js/homelab.js`
  - `docs/assets/`
  - `docs/CNAME`
  - `docs/.nojekyll`
- Added `.gitignore` for editor / OS junk.
- Expanded `README.md` to define portability and separation rules.
- Added `agent-docs/MIGRATION.md` with a move and recovery checklist.
- Added `scripts/verify-standalone.sh` to validate portability assumptions quickly.
- Updated the parent repo's `homelab.html` redirect to use `https://homelab.starlightdaemon.dev/` instead of the old `homelab/` path.

## Why These Changes Matter

- The homelab repo needed to move cleanly without depending on the parent workspace layout.
- Future work should start from clear rules instead of re-auditing every asset path.
- The verification script gives a fast sanity check before or after migration.

## Current State

- `bash scripts/verify-standalone.sh` passes.
- Runtime files do not reference `<StarlightDaemonDev-repo-root>`.
- Lucide icons are rendered locally from `docs/js/homelab.js`; there is no third-party icon script dependency.
- The main homepage card already points to `https://homelab.starlightdaemon.dev`.
- The old redirect page now points to the custom domain.

## Known Intentional External Dependencies

There are no intentional outbound runtime dependencies beyond the canonical site URL.

## Recommended Start For Next Agent

1. `cd <repo-root>`
2. `git status`
3. `bash scripts/verify-standalone.sh`
4. `python3 -m http.server 8123 --bind 127.0.0.1 --directory docs`
5. Open `http://127.0.0.1:8123/`

## Good Next Steps

- Tighten the existing verification script or CI workflow if the repo boundary rules change.
- Build new network-map work inside `network-map/` unless the operator explicitly asks for live-site integration.

## Caution

- Treat this repo as the source of truth and touch the parent workspace only when a parent-site change is intentional.
- The live site runtime is operator-locked. Do not edit `docs/index.html`, `docs/css/homelab.css`, `docs/js/homelab.js`, or anything under `docs/assets/` unless the operator explicitly says to.
- Read `agent-docs/OPERATOR_LOCK.md` before starting work that might affect the live site.
