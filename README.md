# homelab.starlightdaemon.dev

Standalone GitHub Pages repository for the Starlight homelab site.

This repo is intended to remain portable and independently deployable. The site should be able to move out of the parent workspace without code changes.

## Repository Layout

- `docs/` - published GitHub Pages site (source: `/docs` on `main`); nothing outside this directory is served
  - `docs/index.html` - main page
  - `docs/css/homelab.css` - page styling
  - `docs/js/homelab.js` - mobile navigation, inline icons and footer year
  - `docs/assets/` - logo and tool icons used by the site
  - `docs/CNAME` - GitHub Pages custom domain
  - `docs/.nojekyll` - ensures GitHub Pages serves files as-is
  - `docs/robots.txt` - crawler policy for the published site
- `network-map/` - public network-map drafts outside the GitHub Pages site (see [data policy](SECURITY.md))
- `scripts/verify-standalone.sh` - portability check for local assets and repo metadata
- `agent-docs/MIGRATION.md` - quick move / rebuild checklist

## Separation Rules

- Keep all site assets inside this repository.
- Use relative paths for local CSS, JS, and image assets.
- Do not introduce references to the parent workspace path.
- Treat this repository as the source of truth for `homelab.starlightdaemon.dev`.

## Operator Lock

- The live site runtime is operator-locked.
- Do not modify `docs/index.html`, `docs/css/homelab.css`, `docs/js/homelab.js`, or anything under `docs/assets/` unless the operator explicitly approves it.
- Draft or exploratory work, including a more accurate network map, should stay outside the live site runtime until integration is explicitly requested.
- Use `network-map/` as the default workspace for that separate work.

## Runtime Boundary

- Local runtime assets should load from this repository only.
- Intentional outbound runtime URLs are currently limited to the canonical site URL `https://homelab.starlightdaemon.dev/`.
- New third-party runtime scripts or styles should be treated as portability regressions.

## Local Preview

```bash
python3 -m http.server 8123 --bind 127.0.0.1 --directory docs
```

Open `http://127.0.0.1:8123/`.

## Standalone Verification

Use a Git checkout with Bash, Python 3.9 or newer, ripgrep with PCRE2, Git, awk, sort, sha256sum and diff. The site itself needs no installation or build step.

```bash
bash scripts/verify-standalone.sh
```

The verifier checks the published file list, local HTML and CSS references, navigation targets, browser policy, icon checksums and custom domain. It also checks the reviewed workflow digest. After an approved workflow change, review the entire file and update the digest in `scripts/verify-standalone.sh` using `sha256sum .github/workflows/verify-standalone.yml`. This detects accidental changes. Repository permissions and required reviews remain separate controls.

Run the verifier regression tests on temporary copies and check JavaScript syntax locally (Node.js required for the second command).

```bash
python3 scripts/test-standalone.py
node --check docs/js/homelab.js
```

## Security and Third-Party Assets

- `SECURITY.md` records the public-data boundary and hosting-header limitations.
- `THIRD_PARTY_NOTICES.md` records the ownership and repository provenance of bundled product icons.

## CI

GitHub Actions runs the standalone verification script on pushes and pull requests:

- `.github/workflows/verify-standalone.yml`

## Publish Target

- GitHub repository: `https://github.com/StarlightDaemon/homelab.starlightdaemon.dev.git`
- GitHub Pages source: `main` branch, `/docs` directory
- Custom domain: `homelab.starlightdaemon.dev`
- Expected GitHub Pages site owner: `StarlightDaemon`

## DNS

Create a Cloudflare `CNAME` record:

- Name: `homelab`
- Target: `starlightdaemon.github.io`

Then configure the repository's GitHub Pages custom domain to:

- `homelab.starlightdaemon.dev`

## Migration

See `agent-docs/MIGRATION.md` for the fast move / recovery checklist.

For the current handoff, start with the [repository instructions](AGENTS.md), [current state](.raiden/state/CURRENT_STATE.md), and [open work](.raiden/state/OPEN_LOOPS.md).
