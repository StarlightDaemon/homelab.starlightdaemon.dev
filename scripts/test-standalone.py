"""Exercise the verifier on disposable copies of the public inputs."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ".github/workflows/verify-standalone.yml"
HTML = "docs/index.html"


class Verification(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in ("docs", "scripts", "agent-docs", ".github/workflows"):
            shutil.copytree(ROOT / folder, self.root / folder)
        for name in ("README.md", "SECURITY.md", "THIRD_PARTY_NOTICES.md", ".gitignore"):
            shutil.copy(ROOT / name, self.root)
        # Read the checkout index without initializing a new repository.
        git_dir = subprocess.check_output(
            ["git", "rev-parse", "--absolute-git-dir"], cwd=ROOT, text=True
        ).strip()
        self.env = dict(os.environ, GIT_DIR=git_dir, GIT_WORK_TREE=str(self.root))

    def verify(self):
        return subprocess.run(
            ["bash", "scripts/verify-standalone.sh"], cwd=self.root, env=self.env,
            text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )

    def test_clean(self):
        result = self.verify()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_regressions(self):
        cases = [
            (HTML, "Content-Security-Policy", "disabled-policy"),
            (HTML, "script-src 'self'", "script-src *"),
            (HTML, "js/homelab.js", "js/missing.js"),
            (HTML, "#pipeline", "#absent"),
            (HTML, 'src="js/homelab.js"', ""),
            (HTML, "assets/thinker-logo.png", "../README.md"),
            ("docs/css/homelab.css", "sonarr.png", "missing.png"),
            ("docs/js/homelab.js", "", "// HTTPS://example.invalid/script"),
            ("docs/assets/tool-icons/jellyfin.svg", "", "extra"),
            (HTML, "</body>", '<script src="HTTPS://example.invalid/a"></script></body>'),
            (HTML, "</body>", '<script src="https:example.invalid"></script></body>'),
            ("docs/css/homelab.css", "", 'a{background:url("//example.invalid/a")}'),
            ("docs/css/homelab.css", "", "a{background:url('/asset')}"),
            ("docs/js/homelab.js", "", "// /home/example/project"),
            ("docs/js/homelab.js", "", r"// E:\example\project"),
            ("docs/assets/tool-icons/.extra", "", "extra"),
            ("docs/assets/extra.html", "", "extra"),
            ("docs/CNAME", "", "second.invalid\n"),
            (WORKFLOW, "contents: read", "contents: read\n  issues: write"),
            (WORKFLOW, "steps:", "steps:\n      - uses: example/action@main"),
        ]
        for name, old, new in cases:
            with self.subTest(path=name, change=new):
                path = self.root / name
                original = path.read_bytes() if path.exists() else None
                try:
                    text = (original or b"").decode()
                    self.assertIn(old, text)
                    path.write_text(text.replace(old, new, 1) if old else text + "\n" + new)
                    self.assertNotEqual(self.verify().returncode, 0)
                finally:
                    if original is None:
                        path.unlink()
                    else:
                        path.write_bytes(original)

    def test_no_checkout(self):
        self.env.pop("GIT_DIR")
        self.env.pop("GIT_WORK_TREE")
        result = self.verify()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Git checkout", result.stdout)

    def test_symlink(self):
        (self.root / "docs/extra").symlink_to("../README.md")
        result = self.verify()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Symlinks", result.stdout)

    def test_url_redaction(self):
        with (self.root / HTML).open("a") as page:
            page.write('<img src="https://example.invalid/private-marker">')
        result = self.verify()
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("private-marker", result.stdout)


if __name__ == "__main__":
    unittest.main()
