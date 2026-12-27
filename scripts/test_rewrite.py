import unittest

from build_rewrite import build


class RewriteTests(unittest.TestCase):
    def test_order_switches_and_deduplication(self):
        first = "^https://one.example/ url reject"
        last = "^https://two.example/ ^POST url-and-header reject-200"
        config = f"""hostname = one.example
{first}
https://off.example/a, tag=Off, enabled=false
https://on.example/b, tag=On, enabled=true"""
        data = {"https://on.example/b": f"""# ignored
hostname = ONE.example, two.example
host, filter.example, reject
{first}
{last}"""}
        result = build(config, data.__getitem__)
        self.assertEqual(result.count(first), 1)
        self.assertLess(result.index(first), result.index(last))
        self.assertNotIn("filter.example", result)
        self.assertNotIn("off.example", result)
        self.assertTrue(result.endswith("hostname = one.example, two.example\n"))

    def test_invalid_sources_abort(self):
        config = "https://on.example/b, tag=On, enabled=true"
        for body in ("", "<html>Forbidden</html>", "hostname = *", "[mitm]", "host, site.example, direct"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                build(config, lambda _: body)
        with self.assertRaises(OSError):
            build(config, lambda _: self.fail_download())

    @staticmethod
    def fail_download():
        raise OSError("unavailable")

    def test_private_link_is_never_fetched(self):
        with self.assertRaises(ValueError):
            build("https://on.example/b?token=test, tag=On, enabled=true", self.fail)
