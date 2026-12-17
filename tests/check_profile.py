"""Validate profile media and repository links without making network requests."""

from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")


class Artwork(HTMLParser):
    def __init__(self):
        super().__init__()
        self.variants = {}
        self.images = []
        self.feed(README)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "source":
            self.variants[attrs.get("media")] = attrs.get("srcset")
        if tag == "img":
            self.images.append(attrs)


class ProfileTests(unittest.TestCase):
    def test_theme_fallback_and_alt_text(self):
        artwork = Artwork()
        self.assertTrue(artwork.images)
        for image in artwork.images:
            self.assertTrue(image.get("alt", "").strip())
            self.assertTrue((ROOT / image["src"]).is_file())
        sizes = []
        for theme in ("light", "dark"):
            path = ROOT / artwork.variants[f"(prefers-color-scheme: {theme})"]
            sizes.append(ElementTree.parse(path).getroot().attrib["viewBox"])
        self.assertEqual(sizes[0], sizes[1])

    def test_svg_accessible_labels(self):
        for path in ROOT.glob("*.svg"):
            with self.subTest(file=path.name):
                svg = ElementTree.parse(path).getroot()
                self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
                elements = {e.get("id"): e for e in svg.iter() if e.get("id")}
                labels = svg.attrib["aria-labelledby"].split()
                self.assertTrue(labels)
                for label in labels:
                    self.assertTrue("".join(elements[label].itertext()).strip())

    def test_public_project_links(self):
        links = re.findall(r"\]\(([^)]+)\)", README)
        for link in links:
            parsed = urlsplit(link)
            if parsed.scheme:
                self.assertEqual(parsed.scheme, "https", link)
                self.assertTrue(parsed.hostname, link)
            else:
                self.assertTrue((ROOT / parsed.path).is_file(), link)
        for project in ("AirTrackpad", "Campus-Rush", "preCoach", "campus-checkout-workflow",
                        "antigravity-doc-preview", "antigravity-toolkit"):
            self.assertIn(f"https://github.com/Zou-Zhongyuan/{project}", links)


if __name__ == "__main__":
    unittest.main()
