# Open Loops

<!-- Statuses: open · deferred · held: <who> · no-action · accepted · closed. Each active item: ID, status, gate owner, next step or restart condition, evidence. IDs never change or get reused. Entries below stay in their original order. -->

## Active

- **OL-001 · held: owner · gate: owner** · Integrate the network map into the live site. Restarts when: a public-safe map exists and the owner approves its integration.
- **OL-008 · held: repository administrator** · Apply and verify the [approved publication protections](#ol-008).

## OL-001

- Title: Network map integration into live site
- Status: held: owner (review and approval of `network-map/`)
- Gate: operator
- Why it matters: `network-map/` contains an outline. A public-safe diagram or populated public summary still needs to be prepared and reviewed.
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

## OL-004

- Status: closed.
- The topology template requested operational data in public Git. The template and contributor guidance now restrict entries to approved public information. The baseline template contained no inventory.

## OL-005

- Status: closed.
- A historical startup prompt directed users to pass a write-capable credential through a conversation. The replacement directs maintainers to the configured authentication route.

## OL-006

- Status: closed.
- The standalone verifier wrote to a predictable shared temporary file and could accept scanner errors. It now keeps matches in memory and propagates search failures. Isolated checks also cover missing or switched icons, the checkout pin and malformed custom-domain records.

## OL-007

- Status: closed with owner-approved site maintenance.
- Small section and hero labels needed stronger foreground contrast. Narrow viewports and the desktop transition could overflow horizontally. Check the rendered site at both ends of the breakpoint when changing layout or colors.

## OL-008

- Status: held for a repository administrator. The owner approved the policy. The [publication rule](../../AGENTS.md#publication-surface) covers every main merge because [Pages rebuilt after a records and tooling change](https://github.com/StarlightDaemon/homelab.starlightdaemon.dev/actions/runs/50530207269).
- Apply the approved policy to [protect-main](https://github.com/StarlightDaemon/homelab.starlightdaemon.dev/rules/16458457). Target only `main`, with no bypass actors. Block deletion and force pushes. Require a PR with zero mandatory approvals and the GitHub Actions `verify` check, without requiring an up-to-date branch.
- Confirm the effective rules for `main` and agent branches by reading them back. Verify that the main commit and Pages deployment are unchanged. Keep publication approval separate from automated checks.

## OL-009

- Status: closed for implementation and local verification. The owner approved the three stylesheet repairs. Publication requires separate approval.
- The workflow branch now fits below the main card until the full connector fits beside it. Navigation reserves space for the wordmark and Remote Access labels stack on small screens. See [browser verification](WORK_LOG.md#ol-009-responsive-layout).

## OL-010

- Status: closed. The verifier missed policy, file and reference regressions and printed unexpected URLs. The [regression suite](../../scripts/test-standalone.py) checks rejection and redaction on temporary copies.
