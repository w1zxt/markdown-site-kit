import tempfile
import unittest
from pathlib import Path

from sitegen import build_site, slugify


class SiteGeneratorTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello World!"), "hello-world")
        self.assertEqual(slugify("Привет мир"), "привет-мир")

    def test_build_site(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "content"
            output = root / "dist"
            source.mkdir()
            (source / "about-us.md").write_text("# About Us\n\nA small page.", encoding="utf-8")
            generated = build_site(source, output)
            self.assertTrue((output / "index.html").exists())
            self.assertTrue((output / "about-us.html").exists())
            self.assertTrue((output / "style.css").exists())
            self.assertEqual(len(generated), 2)
            self.assertIn("<h1>About Us</h1>", (output / "about-us.html").read_text())

    def test_empty_source_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "content"
            source.mkdir()
            with self.assertRaises(ValueError):
                build_site(source, Path(directory) / "dist")


if __name__ == "__main__":
    unittest.main()
