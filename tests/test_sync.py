import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from common import has_tag, split_caption, select_posts, g2j, fa_date  # noqa: E402
import sync_instagram as s  # noqa: E402


class T(unittest.TestCase):
    def test_has_tag(self):
        self.assertTrue(has_tag("سلام #سایت", "سایت"))
        self.assertTrue(has_tag("x #سایت\ny", "#سایت"))
        self.assertTrue(has_tag("#SITE", "site"))
        self.assertFalse(has_tag("#سایتها", "سایت"))
        self.assertFalse(has_tag("بدون هشتگ", "سایت"))
        self.assertFalse(has_tag(None, "سایت"))

    def test_split(self):
        t, tags = split_caption("متن اصلی\n#سایت #قهوه #دست_ساز", "سایت")
        self.assertEqual(t, "متن اصلی")
        self.assertEqual(tags, ["قهوه", "دست ساز"])

    def test_select_hide_pin_order(self):
        m = [{"id": "a", "caption": "#سایت", "timestamp": "2026-01-01"}, {"id": "b", "caption": "#سایت", "timestamp": "2026-03-01"},
             {"id": "c", "caption": "no", "timestamp": "2026-04-01"}, {"id": "d", "caption": "#سایت", "timestamp": "2026-02-01"}]
        self.assertEqual([x["id"] for x in select_posts(m, "سایت")], ["b", "d", "a"])
        self.assertEqual([x["id"] for x in select_posts(m, "سایت", hide=["b"])], ["d", "a"])
        self.assertEqual([x["id"] for x in select_posts(m, "سایت", pin=["a"])], ["a", "b", "d"])
        self.assertEqual(len(select_posts(m, "سایت", limit=1)), 1)

    def test_jalali(self):
        self.assertEqual(g2j(2026, 12, 12), (1405, 9, 21))
        self.assertEqual(g2j(2026, 3, 21), (1405, 1, 1))
        self.assertEqual(fa_date("2026-12-12T10:00:00+0000"), "۲۱ آذر ۱۴۰۵")

    def test_image_urls(self):
        self.assertEqual(s.image_urls({"media_type": "IMAGE", "media_url": "u"}), ["u"])
        self.assertEqual(s.image_urls({"media_type": "VIDEO", "media_url": "v", "thumbnail_url": "t"}), ["t"])
        car = {"media_type": "CAROUSEL_ALBUM", "children": {"data": [{"media_type": "IMAGE", "media_url": "1"}, {"media_type": "VIDEO", "thumbnail_url": "2"}]}}
        self.assertEqual(s.image_urls(car), ["1", "2"])

    def test_redact(self):
        self.assertEqual(s.redact("err TOKEN123 x", "TOKEN123"), "err *** x")


if __name__ == "__main__":
    unittest.main()
