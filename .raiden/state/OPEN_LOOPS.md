# Open Loops

<!-- Statuses: open · deferred · held: <who> · no-action · accepted · closed. Each active item: ID, status, gate owner, next step or restart condition, evidence. IDs never change or get reused. Entries below stay in their original order. -->

## Active

- **OL-001 · held: owner · gate: owner** · Integrate the network map into the live site. Restarts when: the owner reviews `network-map/` and approves integration (the live files are locked until then). OL-002 and OL-003 are closed.

## OL-001

- Title: Network map integration into live site
- Status: held: owner (review and approval of `network-map/`)
- Gate: operator
- Why it matters: `network-map/` contains topology drafts that represent the intended live state of the site's network section, but they have not yet been reviewed and approved for integration.
- Owner: operator review required before integration; agent can do the work once approved.
- Success condition: operator reviews `network-map/` content, approves integration, and the live site is updated and CI passes.

## OL-002

- Title: Pages/structural exposure follow-up from the 2026-07-09 live-exposure scrub
- Status: **closed 2026-07-26 — resolved (verified, not assumed).**
- Origin: the 2026-07-09 live-exposure scrub recorded in `WORK_LOG.md` ended
  with "Content scrub only; Pages/structural exposure itself is a separate
  follow-up." That follow-up was tracked in no loop and no decision — the
  2026-07-25 fleet probe named it as a finding that had rotted with nowhere to
  live. Filed and dispositioned here per framework decision `Raiden:D-0058`.
- Disposition — **resolved**: the follow-up was in fact completed the same day,
  by the "Pages source moved to /docs; repo-internal paths de-published" work
  logged immediately after it. Only the tracking was missing, not the work.
- Evidence re-verified on disk 2026-07-26: `docs/` holds the served site
  (`index.html`, `CNAME`, `.nojekyll`, `robots.txt`, `css/`, `js/`, `assets/`);
  the repo root carries neither `CNAME` nor `.nojekyll`, so it is no longer the
  Pages root; `.raiden/` and `agent-docs/` are therefore no longer live-served.
  `CURRENT_STATE.md` states the same, and `scripts/verify-standalone.sh` was
  updated to assert the `docs/`-rooted layout.
- Gate: none (closed)
- Not in scope of this closure: `network-map/` remains deliberately unpublished
  at repo root, gated on operator approval by D-003 and OL-001. That is a
  separate live loop and is untouched here.

## OL-003

- Title: Necessity review of Windows-era tooling and notes
- Status: **closed 2026-12-03 — owner decided each item (W1 removed; W2, W3 kept).**
- Gate: operator
- Origin: 2026-12-03 sweep after the repo moved from a Windows checkout to
  Linux. The repo has no Windows scripts (no PowerShell, batch, registry or
  shortcut files) and nothing Windows-specific in CI. What remains is
  listed below, grouped by category. Each item is flagged for removal once
  the owner confirms it is no longer needed.
- Items:
  - **W1 · line-ending (CRLF) workaround, docs** · `AGENTS.md`, "Run and
    test": the paragraph saying the standalone check fails on Windows with
    `core.autocrlf` on. Needed only while anyone runs the check from a
    Windows checkout. Remove if not; the alternative that makes it moot on
    every OS is a `.gitattributes` with `* text=auto eol=lf`.
    Recommendation: remove (or replace with `.gitattributes`).
  - **W2 · line-ending tolerance, code** · `scripts/verify-standalone.sh`,
    CNAME check: `tr -d '\r\n'` also strips a Windows carriage return.
    Costs nothing and the newline strip is needed anyway.
    Recommendation: keep.
  - **W3 · Windows Explorer ignore rule** · `.gitignore`: `Thumbs.db`.
    Harmless and free; protects against a stray file if anyone edits from
    Windows again. Recommendation: keep unless the repo should list only
    rules for platforms in use.
- Out of scope (history, not tooling): `WORK_LOG.md` entries about earlier
  machine moves. Workspace-level Windows-era notes and backups live outside
  the repo and are tracked in the workspace hand-over notes.
- Success condition: each item has a keep or remove decision; removals are
  merged and the standalone check passes.
- Disposition (owner, 2026-12-03, accepting the recommendations above):
  - W1: removed from `AGENTS.md`. The repo is checked out with LF endings
    and no Windows checkout is in use.
  - W2: kept (harmless; the newline strip is needed anyway).
  - W3: kept (harmless ignore rule).
  - Workspace-level items are dispositioned in the workspace hand-over
    notes.
