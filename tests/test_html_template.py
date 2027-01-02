import re
import unittest
from pathlib import Path

TEMPLATE = Path(__file__).parent.parent / "skills/docs-html/template.html"


class HtmlTemplate(unittest.TestCase):
    def test_text_stops_growing_on_a_big_monitor(self):
        css = TEMPLATE.read_text(encoding="utf-8")
        for selector, most in {"body": 1.25, "h1": 3.5, "h2": 2.25}.items():
            with self.subTest(selector):
                rule = re.search(rf"^{selector}\{{[^}}]*?font(?:-size)?:[^;}}]*?clamp\([^,]+,[^,]+,([\d.]+)rem\)", css, re.M)
                self.assertIsNotNone(rule, "no size with an upper limit in rem")
                self.assertLessEqual(float(rule[1]), most)


if __name__ == "__main__":
    unittest.main()
