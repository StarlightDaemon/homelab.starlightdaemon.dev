# Work Log

## 2026-12-19

### OL-009 responsive layout

- Chrome 158 on Linux checked every integer viewport width from 320 through 1440 CSS pixels, plus 1536 and 1920. No page overflow, navigation collisions, overlapping workflow cards, misplaced branch connectors or clipped Remote Access labels were detected.
- At 375px each Remote Access pill had 260px of interior width. At 1000px the side cards started 16px below Media Managers. At 1100px the first navigation link cleared the wordmark by 169px.
- Verified keyboard activation of the menu at 375, 460, 461 and 900px and its reset at 901px. Desktop links took focus at 901, 1100, 1240 and 1241px. Standalone verification, all five regression tests and JavaScript syntax passed.

### Audit baseline

- Local Chrome measurements at 70454f0 confirmed the layout defects in OL-009. At 1000px the workflow overlap was 109px. At 1100px the navigation overlap was 18px. At 375px the three 80px pill interiors needed 109, 92 and 105px.
- Followed up on verifier coverage in OL-010 and corrected recovery instructions. No site or workflow edits.
- Earlier maintenance in PR #5 (70454f0) added notices for the inline icons.

## 2026-12-03 — Repository audit and maintenance

- Reviewed the published tree, repository history, public documentation, legacy prompts and verification controls. Updated disclosure guidance and verification checks. See OL-004 through OL-008 for dispositions.
- The operator approved correcting label contrast, responsive layout and navigation, policy ordering and storage-snapshot dating. Network-map integration remains separate under OL-001.

## 2026-12-03 — Windows-era tooling review (OL-003)

- After the move from a Windows checkout to Linux, swept tracked and ignored files, the commit hook and CI for Windows-specific tooling. No Windows scripts were found.
- Filed three small Windows-era items as OL-003; the owner accepted the recommendations: removed the CRLF caveat from `AGENTS.md`, kept the carriage-return strip in the CNAME check and the `Thumbs.db` ignore rule. OL-003 closed. The standalone check passed.

## 2026-09-06 — Workspace audit remediation

- Remediated all seven findings from `audit-reports/audit-2026-09-06-4aa0424.md` under explicit operator direction.
- Restricted every documented preview command to the `docs/` tree on `127.0.0.1`; a contained local test returned the site at `/` and `404` for `/.raiden/README.md`.
- Updated `actions/checkout` from pinned v4.3.1 to pinned v7.0.1, set `contents: read`, and disabled persisted checkout credentials.
- Added secret-file ignore patterns with explicit exceptions for shareable environment templates.
- Removed the ineffective meta-delivered `frame-ancestors` directive and documented the GitHub Pages limitation, current low-risk acceptance, and required future response header in `SECURITY.md`.
- Confirmed the site is an intentionally public architecture reference, changed the conflicting footer label, and documented the public-data boundary.
- Added `THIRD_PARTY_NOTICES.md` with repository provenance, official owner references, checksums, and an explicit statement that the original download URLs were not retained.
- Expanded `scripts/verify-standalone.sh` to prevent regressions across the remediated controls. The full verification suite, JavaScript syntax check, Gitleaks working-tree scan, external notice-link check, and contained preview test passed.

## 2026-05-15 — RAIDEN state population

- State files populated from README, git history, and CI configuration.
- Session-startup prompt seeded to `.raiden/local/prompts/` (D-0039 one-off seed; prompt was already present from 2026-05-15 incident resolution).

## 2026-05-15 — RAIDEN Edict v0.2.0 → v0.4.0 install

- RAIDEN Instance installed and migrated to v0.4.0; WORKSPACE_AUDIT_PROTOCOL.md in Writ.

## 2026-06-04 — Edict v0.6.0 upgrade

- Added managed `AGENTS.md` entry point (`docs/AGENTS.md` redirect).
- Applied Edict v0.6.0: installed managed `AGENTS.md` in `.raiden/writ/`.

## 2026-06-07 — Edict v0.6.1 upgrade

- Applied Edict v0.6.1: corrected macOS path in `.raiden/writ/AGENTS.md`.

## 2026-06-07 — WSL→macOS migration remediation

- Remediated paths, `mapfile` portability, and state drift introduced by WSL-to-macOS environment move.
- Updated `CURRENT_STATE.md` to reflect post-remediation state.

## 2026-06-12 — Edict v1.0.0 upgrade

- Applied Edict v1.0.0: updated RAIDEN Instance managed core to v1.0.0.

## 2026-06-22 — Audit and remediation pass

- Security hardening, accessibility improvements, portability fixes, and dead-code removal across site runtime files.

## 2026-07-09 — Live-exposure scrub: absolute machine paths in tracked docs

- Audit found tracked files under `.raiden/local/` (README.md and two prompts) contained an operator's absolute machine paths, live-served by this repo's Pages deployment (`.nojekyll`, root-served). Replaced with a generic `<workspace>/...` placeholder.
- Verified a repo-wide machine-path grep and a separate personal-identifier grep both return zero hits post-fix.
- Content scrub only; Pages/structural exposure itself is a separate follow-up.

## 2026-07-09 — Edict v2.0.0 + state normalization

- Applied Edict v2.0.0: added managed `ROUTING_POLICY.md`, removed managed `MODEL_TIERS.md` (`managed_file_removal`, expected); hook unchanged.
- Stamped `state_schema_version: 2` into `.raiden/instance/metadata.json`.
- Replaced local overlay `MODEL_MAP.md` with `ROUTING.md` (routing ladder, R1-R4 plus offload pool).
- Normalized state files per the Fact-Home Rule: removed hand-written "Last updated" footer and the restated Edict-version claim from `CURRENT_STATE.md`; converted its loop-status restatement to a bare `OL-001` citation.

## 2026-07-09 — Pages source moved to /docs; repo-internal paths de-published

- Restructured the repo so GitHub Pages serves `docs/` instead of the repo root, so `.raiden/` and other repo-internal paths stop being live-served alongside the site.
- Moved live runtime files into `docs/`: `index.html`, `CNAME`, `.nojekyll`, `robots.txt`, `css/`, `js/`, `assets/`.
- Found a pre-existing, unrelated `docs/` directory containing repo-internal agent handoff notes (`MIGRATION.md`, `NEXT_AGENT_PROMPT.md`, `OPERATOR_LOCK.md`, `STARTUP_NOTE.md`) that collided with the new site directory. Relocated it to `agent-docs/` and updated all cross-references (`README.md`, the relocated files themselves, `CURRENT_STATE.md`).
- Deliberately did **not** move `network-map/` into `docs/`, despite it being named as site content in the dispatch instructions: D-003 and OL-001 both gate `network-map/` integration into the live site on explicit operator approval, which has not been given. Moving it into the published tree would have completed that integration without the required approval. Left it at repo root, unpublished, as before.
- Updated `scripts/verify-standalone.sh` (and implicitly its CI workflow) to check `docs/index.html`, `docs/css/`, `docs/js/`, `docs/assets/`, `docs/CNAME`, `docs/.nojekyll` instead of the old root-level paths.
- Flipped the Pages API config (`source.branch=main`, `source.path=/docs`) and verified the change via `gh api .../pages`.

## Pre-RAIDEN notable events

- Repo decoupled from starlightdaemon.dev submodule; standalone deployment established.
- Standalone portability hardened: `verify-standalone.sh` CI workflow added.
- FlareSolverr leaf, pixel-mapped layout, and side column improvements shipped.
- Operator lock and agent guidance documented in README.
