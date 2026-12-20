import unittest
import refresh as r

class FeedTests(unittest.TestCase):
    def test_metadata(self):
        d = dict(full_name="a/fox", license={"spdx_id":"MIT"}, fork=False, archived=False,
                 private=False, size=120, language="Swift", description="Skydive desktop assistant")
        self.assertIn("Swift",r.project(d, ""))
        for extra in [dict(fork=True),dict(license=None),dict(private=True),dict(archived=True),
                      dict(full_name="evil/x](bad"),dict(description="Parachute shop")]:
            self.assertIsNone(r.project({**d,**extra}, ""))

    def test_media(self):
        case = dict(source=dict(url="https://x.com/fox/status/2132738801915105691",platform="X"),
                    id="SD-1300",en=dict(title="A [new] tablet <b>demo</b>"),status="partial")
        line=r.demo(case)
        self.assertIn("Partial",line)
        self.assertNotIn("<b>",line)
        self.assertNotIn("[new]",line)
        case["source"]["url"]="https://example.com/fox/status/2132738801915105691"
        self.assertIsNone(r.demo(case))

    def test_stable_releases(self):
        d = dict(tagName="v1.2", publishedAt="2026-12-20T20:30:00Z")
        line = r.release("a/repo",d)
        self.assertEqual(r.repos(line),{"a/repo"})
        self.assertIsNone(r.release("a/repo",dict(d,isPrerelease=True)))
        self.assertIsNone(r.release("a/repo",dict(d,tagName="v1)[]()")))
        self.assertIsNone(r.release("a/repo",dict(d,publishedAt="2023-12-01")))

    def test_repeat(self):
        groups={k:["A public link"] for k in r.SECTIONS}
        self.assertEqual(r.sections(r.render(groups)),groups)
        self.assertEqual(r.repos("(https://github.com/Foo/OpEn-Skydive)"),{"foo/open-skydive"})
