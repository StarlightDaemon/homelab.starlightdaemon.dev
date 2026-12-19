# Next Agent Prompt

> Historical note. Start with the [current repository instructions](../AGENTS.md) for claims, operator approval and publication rules.

The following prompt records the earlier separation effort.

## Recommended Prompt

You are working in `<repo-root>`, which is the standalone Git repo for the `homelab.starlightdaemon.dev` site.

Your job is to continue hardening this standalone homelab repo so it can be cloned, verified, and redeployed quickly without depending on the parent repo layout.

Start by reading:

- `README.md`
- `agent-docs/STARTUP_NOTE.md`
- `agent-docs/MIGRATION.md`

Then do this immediately:

1. Run `git status` inside `<repo-root>`
2. Run `bash scripts/verify-standalone.sh`
3. If needed, start a preview server with `python3 -m http.server 8123 --bind 127.0.0.1 --directory docs`

Current known state:

- The homelab site is already self-contained at the repo level.
- Runtime files are published from `docs/`: `docs/index.html`, `docs/css/`, `docs/js/`, `docs/assets/`, `docs/CNAME`, `docs/.nojekyll`. GitHub Pages source is `main` / `/docs`.
- The verification script currently passes.
- The parent repo homepage card already links to `https://homelab.starlightdaemon.dev`.
- The old parent repo redirect file `<StarlightDaemonDev-repo-root>/homelab.html` was updated to point to the custom domain instead of the old `homelab/` path.

Constraints:

- Treat this repo as the source of truth for the homelab site.
- Do not introduce dependencies on `<StarlightDaemonDev-repo-root>`.
- Keep local asset references relative.
- This repo is already extracted from the parent workspace.
- The live site runtime is operator-locked. Do not edit `docs/index.html`, `docs/css/homelab.css`, `docs/js/homelab.js`, or anything under `docs/assets/` unless the operator explicitly approves it.
- Use `network-map/` for separate topology, diagram, and draft work until integration is explicitly requested.
- If you also touch the old parent workspace, do not revert unrelated changes there.

Primary next-step goals:

- Audit whether any remaining outbound references should be removed for stronger isolation.
- If useful, tighten the existing verification script, CI, or documentation that preserves the repo separation contract.

When you report back, focus on:

- What still prevents a fully clean separation
- What is already portable as-is today
- The smallest next change that improves portability or deployment speed

## Short Version

Continue hardening the standalone `homelab.starlightdaemon.dev` repo in `<repo-root>`. Read the startup docs, run `git status`, run `bash scripts/verify-standalone.sh`, preview if needed, then improve portability without introducing new parent-repo dependencies.
