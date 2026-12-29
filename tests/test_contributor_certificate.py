"""Offline checks for the project-issued recognition certificate."""
import importlib.util
import re
import unittest
from pathlib import Path

CERT_DIR = Path(__file__).resolve().parents[1] / ".github" / "certificates"
spec = importlib.util.spec_from_file_location("recognition_certificate", CERT_DIR / "render.py")
assert spec is not None and spec.loader is not None
certificate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(certificate)


class ContributorCertificateTests(unittest.TestCase):
    def test_rendered_pdf_has_valid_reference_and_no_placeholders(self):
        pdf = certificate.render("Contributor-1", "123", "2026-12-29")
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertIn(b"(@Contributor-1) Tj", pdf)
        self.assertIn(b"Pull request #123", pdf)
        self.assertIn(b"29 December 2026  |  UTC", pdf)
        self.assertIn(b"/URI (https://github.com/ppsudipta/HTTP-Release-Gate/pull/123)", pdf)
        self.assertIn(b"not an accredited professional certification", pdf)
        self.assertIn(b"Project Maintainers", pdf)
        self.assertNotIn(b"Sudipta Patra", pdf)
        for marker in (b"CERT_RECIPIENT_", b"CERT_PR_NUMBER_", b"CERT_MERGE_DATE_",
                       b"CERT_VERIFY_LINK_", b"CERT_LINK_"):
            self.assertNotIn(marker, pdf)
        # All original object offsets remain valid after the slot replacement.
        start = int(re.search(rb"startxref\s+(\d+)\s+%%EOF", pdf)[1])
        self.assertEqual(pdf[start:start + 4], b"xref")

    def test_limits_and_unsafe_inputs(self):
        pdf = certificate.render("W" * 39, "1234567890", "2026-09-30")
        self.assertIn(("@" + "W" * 39).encode(), pdf)
        for bad in ("a\nmalicious", "a" * 40, "bad(name)", "bad/name", "bot[bot]"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                certificate.render(bad, "1", "2026-12-29")
        for number, date in (("0", "2026-12-29"), ("1", "2026-02-30"),
                             ("1\n", "2026-12-29")):
            with self.subTest(number=number, date=date), self.assertRaises(ValueError):
                certificate.render("test", number, date)


if __name__ == "__main__":
    unittest.main()
