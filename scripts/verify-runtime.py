"""Check the published file set and references used by this single-page site."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

SITE = Path("docs")
CANONICAL = "https://homelab.starlightdaemon.dev/"
POLICY = ("default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
          "img-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'")


def check_files():
    expected = {"index.html", ".nojekyll", "CNAME", "robots.txt", "css/homelab.css",
                "js/homelab.js", "assets/thinker-logo.png"}
    for path in [SITE, *SITE.rglob("*")]:
        if path.is_symlink():
            raise SystemExit("Symlinks are not allowed in the published tree.")
        if path.is_dir():
            continue
        # The separate checksum register covers every icon in this directory.
        if path.parent == SITE / "assets/tool-icons" and not path.name.startswith("."):
            continue
        if path.relative_to(SITE).as_posix() not in expected:
            raise SystemExit("Unexpected published file. Review the docs file list.")


def check_reference(source, value):
    # Keep values out of diagnostics. Rejected URLs may contain private data.
    value = value.strip()
    try:
        url = urlsplit(value)
    except ValueError:
        raise SystemExit(f"Malformed reference in {source}.") from None
    relative = unquote(url.path)
    if "\0" in relative:
        raise SystemExit(f"Invalid path in {source}.")
    target = (source.parent / relative).resolve()
    if (not value or url.scheme or url.netloc or value.startswith("/")
            or "\\" in relative or not target.is_relative_to(SITE.resolve())
            or not target.is_file()):
        raise SystemExit(f"Expected a relative reference to an existing file in {source}.")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.policy = False
        self.resources = set()
        self.ids = set()
        self.targets = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "meta" and attributes.get("http-equiv") == "Content-Security-Policy":
            if " ".join(attributes.get("content", "").split()) != POLICY:
                raise SystemExit("Unexpected browser policy in docs/index.html.")
            self.policy = True
        if "id" in attributes:
            self.ids.add(attributes["id"])
        for key, value in attrs:
            if key not in ("href", "src"):
                continue
            if tag == "link" and attributes.get("rel") == "canonical" and value == CANONICAL:
                continue
            if not self.policy:
                raise SystemExit("Browser policy must precede runtime references.")
            if value and value.startswith("#"):
                self.targets.add(value[1:])
            else:
                check_reference(SITE / "index.html", value or "")
                if tag == "script" and key == "src":
                    self.resources.add(urlsplit(value).path)
                if tag == "link" and attributes.get("rel") == "stylesheet" and key == "href":
                    self.resources.add(urlsplit(value).path)


check_files()
page = Page()
page.feed((SITE / "index.html").read_text())
page.close()
if not {"css/homelab.css", "js/homelab.js"} <= page.resources:
    raise SystemExit("Missing stylesheet or script link in docs/index.html.")
if not page.policy or page.targets - page.ids:
    raise SystemExit("Missing browser policy or navigation target in docs/index.html.")

css = SITE / "css/homelab.css"
for match in re.finditer(r"""url\(\s*(['"]?)(.*?)\1\s*\)""", css.read_text(), re.I | re.S):
    check_reference(css, match[2])
