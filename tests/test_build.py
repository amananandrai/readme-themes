import re, shutil, sys, tempfile, unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build as b


class Build(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        p = mock.patch.object(b, "latest_posts", lambda u, c, old: "- [Post](https://dev.to/x/y)")
        p.start()
        self.addCleanup(p.stop)

    def run_with(self, text):
        (self.root / "profile.yml").write_text(text, "utf-8")
        b.build(self.root)
        return (self.root / "README.md").read_text("utf-8")

    def check_files(self, readme):
        for src in re.findall(r'src="([^"]+)"', readme):
            if not src.startswith("https://"):
                self.assertTrue((self.root / src).is_file(), src)
        for svg in (self.root / b.ASSETS).rglob("*.svg"):
            ET.parse(svg)

    def test_full_example(self):
        shutil.copytree(ROOT / "themes/arcane-academy/assets", self.root / "assets")
        r = self.run_with((ROOT / "examples/full.yml").read_text("utf-8"))
        self.check_files(r)
        for s in ("The apprentice", "Spellbook", "Enchanted creations", "Latest scrolls", "crystal ball", "Council", "trinkets"):
            self.assertIn(s, r)

    def test_name_only_hides_empty_sections(self):
        r = self.run_with("name: Jo\nusername: jo\n")
        self.check_files(r)
        self.assertNotIn("## ", r)

    def test_rebuild_is_stable_and_backs_up_once(self):
        (self.root / "README.md").write_text("mine", "utf-8")
        one = self.run_with("name: Jo\nusername: jo\n")
        self.assertEqual((self.root / "README.backup.md").read_text("utf-8"), "mine")
        self.assertEqual(one, self.run_with("name: Jo\nusername: jo\n"))
        self.assertEqual((self.root / "README.backup.md").read_text("utf-8"), "mine")

    def test_text_is_escaped(self):
        r = self.run_with("name: '<b>A & \"B\"'\nbanner_name: AB\nusername: jo\nabout: {learning: 'a | b <img src=x>'}\n")
        self.assertNotIn("<img src=x>", r)
        self.assertIn("a \\| b", r)
        self.check_files(r)

    def test_accents_and_long_names(self):
        self.run_with("name: Željko Ångström-Fernández de la Vega y Montenegro\nusername: jo\n")

    def test_clear_errors(self):
        for text in ("username: jo", "name: A\nusername: jo\ntheme: nope", "name: अमन\nusername: jo",
                     "name: A\nusername: jo\nprojects: [{name: X, repo: a/b, image: missing.png}]",
                     "name: A\nusername: jo\nlinks: {website: 'javascript:alert(1)'}", "name: [", "name: A\nusername: jo\ntech: [python]"):
            with self.subTest(text), self.assertRaises(b.ConfigError):
                self.run_with(text)
            self.assertFalse((self.root / "README.md").exists())


if __name__ == "__main__":
    unittest.main()
