"""Checks for the showcase repository: README parity, local assets and no private data."""
import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "fr": ROOT / "README.fr.md"}
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
# Review notes quote the findings they fix and this file holds the patterns themselves,
# so they are excluded from the private-data scan.
SCAN_EXCLUDE = {
    "docs/audit-0212.md",
    "docs/revue-0212.FINI.md",
    ".claude/settings.json",
    "tests/test_showcase.py",
}


def text(path):
    return path.read_text(encoding="utf-8")


def tracked_text_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True)
    for name in out.stdout.split():
        if name in SCAN_EXCLUDE or name.endswith((".webp", ".png", ".jpg")):
            continue
        yield name, text(ROOT / name)


class ReadmeParity(unittest.TestCase):
    def test_same_sections(self):
        heads = {k: re.findall(r"^#{1,3} ", text(p), re.M) for k, p in READMES.items()}
        self.assertEqual(heads["en"], heads["fr"])

    def test_same_number_of_images_and_bullets(self):
        for pattern in (IMAGE_RE, re.compile(r"^- ", re.M)):
            counts = {k: len(pattern.findall(text(p))) for k, p in READMES.items()}
            self.assertEqual(counts["en"], counts["fr"], pattern.pattern)

    def test_language_switch_links_to_the_other_readme(self):
        self.assertIn("(README.fr.md)", text(READMES["en"]).splitlines()[0])
        self.assertIn("(README.md)", text(READMES["fr"]).splitlines()[0])

    def test_same_figures_in_both_languages(self):
        nums = {k: set(re.findall(r"\b\d+\b", IMAGE_RE.sub("", text(p)))) for k, p in READMES.items()}
        self.assertEqual(nums["en"], nums["fr"])


class LocalAssets(unittest.TestCase):
    def test_images_exist_and_have_descriptive_alt_text(self):
        for path in READMES.values():
            for alt, target in IMAGE_RE.findall(text(path)):
                self.assertTrue((ROOT / target).is_file(), target)
                self.assertGreaterEqual(len(alt), 40, f"alt text too short for {target}")

    def test_relative_links_resolve(self):
        for path in READMES.values():
            for target in LINK_RE.findall(text(path)):
                if not target.startswith(("http://", "https://", "#")):
                    self.assertTrue((ROOT / target).exists(), target)

    def test_svg_diagrams_are_well_formed(self):
        for svg in (ROOT / "docs").glob("*.svg"):
            ET.parse(svg)

    def test_demo_animations_are_light_and_animated(self):
        for webp in (ROOT / "docs").glob("demo*.webp"):
            self.assertLess(webp.stat().st_size, 1_000_000, webp.name)
            with Image.open(webp) as im:
                self.assertGreater(im.n_frames, 1, webp.name)


class NoPrivateData(unittest.TestCase):
    PATTERNS = {
        "e-mail": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
        "IPv4": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "local path": re.compile(r"(/home/|/Users/|C:\\\\Users)"),
        "API key": re.compile(r"(sk-[A-Za-z0-9]{20,}|gsk_[A-Za-z0-9]{20,}|tvly-[A-Za-z0-9]{10,}|AIza[0-9A-Za-z_-]{30,})"),
        "Google Drive link": re.compile(r"drive\.google\.com"),
        "excluded name": re.compile(r"\bdell\b", re.I),
    }

    def test_no_private_data_in_tracked_files(self):
        for name, content in tracked_text_files():
            for label, pattern in self.PATTERNS.items():
                if name.endswith(".svg") and label == "IPv4":
                    continue  # SVG version numbers and coordinates
                self.assertIsNone(pattern.search(content), f"{label} in {name}")


if __name__ == "__main__":
    unittest.main()
