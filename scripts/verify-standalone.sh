#!/usr/bin/env bash

set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

command -v rg > /dev/null 2>&1 || { echo "error: rg (ripgrep) required"; exit 1; }

# A clean search (1) is expected for prohibited patterns. Search errors (2)
# must still fail the check, including in command substitutions.
scan() {
  rg "$@" || [[ $? == 1 ]]
}

reject_matches() {
  local message=$1
  local paths
  shift
  paths="$(scan --files-with-matches "$@")"
  if [[ -n "$paths" ]]; then
    printf '%s\n%s\n' "$message" "$paths" >&2
    exit 1
  fi
}

required_files=(
  "docs/index.html"
  "docs/robots.txt"
  "docs/CNAME"
  "docs/.nojekyll"
  "docs/css/homelab.css"
  "docs/js/homelab.js"
  "docs/assets/thinker-logo.png"
  "SECURITY.md"
  "THIRD_PARTY_NOTICES.md"
)

echo "Checking required files..."
for path in "${required_files[@]}"; do
  if [[ ! -f "$path" ]]; then
    echo "Missing required file: $path" >&2
    exit 1
  fi
done

echo "Checking safe local-preview instructions..."
preview_command="python3 -m http.server 8123 --bind 127.0.0.1 --directory docs"
preview_docs=(
  "README.md"
  "agent-docs/STARTUP_NOTE.md"
  "agent-docs/NEXT_AGENT_PROMPT.md"
  "agent-docs/MIGRATION.md"
)

for path in "${preview_docs[@]}"; do
  if ! rg -Fq "$preview_command" "$path"; then
    echo "Missing safe preview command in $path" >&2
    exit 1
  fi
done

reject_matches "Found a preview command that may expose the repository root or bind beyond loopback." \
  --pcre2 'python3 -m http\.server 8123(?! --bind 127\.0\.0\.1 --directory docs)' "${preview_docs[@]}"

echo "Checking runtime files for parent-workspace references..."
runtime_sources=(docs/index.html docs/css docs/js)
reject_matches "Found workspace-specific references." \
  "/Users/|file://|href=[\"']/|src=[\"']/|url\(/" "${runtime_sources[@]}"

echo "Checking runtime files for unexpected outbound URLs..."
outbound_urls="$(scan -o --no-filename "https?://[^\"' )]+" "${runtime_sources[@]}" | sort -u)"

unexpected_urls=()
while IFS= read -r url; do
  case "$url" in
    ""|http://www.w3.org/2000/svg|https://homelab.starlightdaemon.dev/)
      ;;
    *)
      unexpected_urls+=("$url")
      ;;
  esac
done <<< "$outbound_urls"

if (( ${#unexpected_urls[@]} > 0 )); then
  printf '%s\n' "${unexpected_urls[@]}" >&2
  echo "Found unexpected outbound runtime URLs." >&2
  exit 1
fi

echo "Checking browser-policy and public-classification declarations..."
reject_matches "frame-ancestors is ineffective in a meta-delivered CSP; document it in SECURITY.md instead." \
  "frame-ancestors" docs/index.html

rg -Fq "Public Architecture Reference" docs/index.html || {
  echo "Missing public classification label in docs/index.html" >&2
  exit 1
}

rg -Fq "frame-ancestors 'none'" SECURITY.md || {
  echo "Missing response-header guidance in SECURITY.md" >&2
  exit 1
}

echo "Checking published site discovery and accessibility foundations..."
rg -Fq '<title>StarlightDaemon Homelab</title>' docs/index.html || {
  echo "Missing canonical page title." >&2
  exit 1
}
rg -Fq '<meta name="description" content=' docs/index.html || {
  echo "Missing search description." >&2
  exit 1
}
rg -Fq '<link rel="canonical" href="https://homelab.starlightdaemon.dev/">' docs/index.html || {
  echo "Missing canonical URL declaration." >&2
  exit 1
}
rg -Fq '<meta property="og:title" content=' docs/index.html || {
  echo "Missing Open Graph title." >&2
  exit 1
}
rg -Fq '<a href="#main-content" class="skip-link">' docs/index.html || {
  echo "Missing keyboard skip-navigation link." >&2
  exit 1
}
rg -Fq '<main class="lab-main" id="main-content">' docs/index.html || {
  echo "Missing skip-navigation target and main landmark." >&2
  exit 1
}
rg -Fq 'User-agent: *' docs/robots.txt || {
  echo "Missing crawler policy." >&2
  exit 1
}

echo "Checking CI least-privilege controls..."
workflow=".github/workflows/verify-standalone.yml"
rg -q '^permissions:$' "$workflow" || { echo "Missing workflow permissions block" >&2; exit 1; }
rg -q '^  contents: read$' "$workflow" || { echo "Workflow contents permission is not read-only" >&2; exit 1; }
rg -Fxq '        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1' "$workflow" || {
  echo "Checkout must remain pinned to the reviewed v7.0.1 commit" >&2
  exit 1
}
rg -q '^          persist-credentials: false$' "$workflow" || {
  echo "Checkout credentials must not persist after checkout" >&2
  exit 1
}

echo "Checking secret-file ignore coverage..."
secret_samples=(
  ".env"
  ".env.production"
  "private.key"
  "private.pem"
  "identity.p12"
  "identity.pfx"
  "app.keystore"
  "id_rsa"
  "id_ed25519"
  "credentials.json"
  "service-account-prod.json"
)

for path in "${secret_samples[@]}"; do
  if ! git check-ignore -q "$path"; then
    echo "Secret-bearing sample is not ignored: $path" >&2
    exit 1
  fi
done

for path in ".env.example" ".env.production.example"; do
  if git check-ignore -q "$path"; then
    echo "Shareable environment template is unexpectedly ignored: $path" >&2
    exit 1
  fi
done

echo "Checking third-party icon register..."
# Compare complete manifests so missing files and mismatched rows both fail.
registered_icons="$(awk -F '[[:space:]]*[|][[:space:]]*' '/^\| `/ {
  gsub(/`/, "", $2)
  gsub(/`/, "", $5)
  print $5 "  " $2
}' THIRD_PARTY_NOTICES.md | LC_ALL=C sort)"
actual_icons="$(cd docs/assets/tool-icons && sha256sum -- * | LC_ALL=C sort)"
if [[ "$registered_icons" != "$actual_icons" ]]; then
  echo "Third-party icon files and registered checksums differ." >&2
  diff -u <(printf '%s\n' "$registered_icons") <(printf '%s\n' "$actual_icons") >&2
  exit 1
fi

echo "Checking CNAME..."
if ! awk '{ sub(/\r$/, "") } NR != 1 || $0 != "homelab.starlightdaemon.dev" { exit 1 } END { if (NR == 0) exit 1 }' docs/CNAME; then
  echo "Unexpected CNAME value." >&2
  exit 1
fi

echo "Standalone verification passed."
