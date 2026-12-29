"""Render the reviewed A4 project certificate with no third-party dependencies.

The checked-in PDF template contains embedded font subsets and fixed-size text
slots. Replacement preserves byte lengths, PDF stream lengths and xref offsets.
Only validated ASCII usernames, dates and PR numbers may enter those slots.
"""
import argparse
import base64
import datetime
import re
import zlib
from pathlib import Path

TEMPLATE = Path(__file__).with_name("contributor-template.pdf.zlib.b64")
PAGE_WIDTH = 841.8898
CENTER = PAGE_WIDTH / 2
REPO_URL = "https://github.com/ppsudipta/HTTP-Release-Gate/pull/"
MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")
WIDTHS = {'RECIPIENT': (255, 314, 391, 625, 610, 796, 863, 228, 396, 397, 484, 575, 287, 506, 279, 461, 621, 371, 535, 517, 535, 472, 567, 503, 575, 554, 311, 318, 594, 650, 595, 486, 863, 653, 679, 693, 771, 626, 588, 739, 810, 390, 683, 740, 605, 917, 825, 777, 643, 831, 711, 587, 681, 694, 661, 982, 741, 734, 658, 362, 491, 363, 528, 744, 324, 558, 547, 463, 579, 469, 341, 472, 570, 322, 301, 552, 300, 856, 603, 529, 583, 551, 470, 420, 353, 597, 525, 680, 565, 482, 464, 361, 369, 361, 645), 'PR': (233, 288, 369, 620, 574, 728, 898, 209, 318, 318, 481, 574, 271, 481, 270, 368, 645, 383, 523, 488, 528, 459, 561, 455, 561, 553, 290, 296, 602, 635, 602, 508, 884, 667, 672, 705, 776, 634, 592, 735, 800, 376, 364, 714, 611, 927, 722, 793, 641, 793, 692, 584, 668, 689, 668, 968, 691, 623, 602, 322, 368, 322, 529, 591, 296, 518, 586, 496, 598, 504, 352, 553, 608, 315, 297, 585, 311, 905, 614, 565, 600, 585, 467, 462, 352, 606, 508, 787, 536, 519, 474, 333, 253, 333, 668), 'SANS': (260, 267, 401, 646, 572, 823, 730, 221, 296, 296, 552, 572, 245, 322, 266, 367, 572, 572, 572, 572, 572, 572, 572, 572, 572, 572, 266, 266, 572, 572, 572, 429, 899, 633, 648, 631, 729, 556, 516, 728, 738, 279, 267, 614, 519, 903, 754, 779, 602, 779, 618, 549, 553, 728, 595, 926, 577, 560, 571, 329, 367, 329, 542, 448, 577, 556, 613, 476, 613, 561, 339, 548, 614, 253, 253, 525, 253, 930, 614, 604, 613, 613, 408, 477, 353, 614, 501, 778, 524, 504, 468, 379, 551, 379, 572)}


def width(text: str, font: str, size: float) -> float:
    return sum(WIDTHS[font][ord(c) - 32] for c in text) * size / 1000


def put_text(pdf: bytes, marker: bytes, value: str, center: float, size: float,
             font: str, max_width: float) -> bytes:
    """Replace one preallocated, uncompressed PDF text line in place."""
    pattern = rb"(?m)^BT 1 0 0 1 [-\d.]+ ([-\d.]+) Tm (/F\d+\+0) [-\d.]+ Tf [-\d.]+ TL \(" + marker + rb"X+\) Tj T\* ET[^\r\n]*$"
    matches = list(re.finditer(pattern, pdf))
    if len(matches) != 1:
        raise ValueError("Certificate template text slot missing or duplicated")
    match = matches[0]
    size = min(size, size * max_width / width(value, font, size))
    x = center - width(value, font, size) / 2
    literal = value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    line = (f"BT 1 0 0 1 {x:.4f} {match[1].decode()} Tm {match[2].decode()} "
            f"{size:.4f} Tf {size * 1.2:.4f} TL ({literal}) Tj T* ET").encode("ascii")
    if len(line) > len(match[0]):
        raise ValueError("Certificate text does not fit its reserved slot")
    return pdf[:match.start()] + line.ljust(len(match[0]), b" ") + pdf[match.end():]


def render(username: str, number: str, merged_date: str) -> bytes:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", username):
        raise ValueError("Invalid contributor username")
    if not re.fullmatch(r"[1-9][0-9]{0,9}", number):
        raise ValueError("Invalid pull request number")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", merged_date):
        raise ValueError("Invalid merge date")
    date = datetime.date.fromisoformat(merged_date)
    label = f"{date.day} {MONTHS[date.month - 1]} {date.year}  |  UTC"
    url = REPO_URL + number
    original = zlib.decompress(base64.b64decode(TEMPLATE.read_bytes()))
    pdf = put_text(original, b"CERT_RECIPIENT_", f"@{username}", CENTER, 43,
                   "RECIPIENT", 650)
    pdf = put_text(pdf, b"CERT_PR_NUMBER_", f"Pull request #{number}",
                   PAGE_WIDTH - 197, 15, "PR", 210)
    pdf = put_text(pdf, b"CERT_MERGE_DATE_", label, PAGE_WIDTH - 197, 9.2,
                   "SANS", 205)
    pdf = put_text(pdf, b"CERT_VERIFY_LINK_", f"Verification: {url}", CENTER,
                   9.1, "SANS", 690)

    pattern = rb"\(" + re.escape(REPO_URL.encode()) + rb"CERT_LINK_X+\)"
    matches = list(re.finditer(pattern, pdf))
    if len(matches) != 1:
        raise ValueError("Certificate template link slot missing or duplicated")
    link = matches[0]
    value = f"({url})".encode("ascii")
    if len(value) > len(link[0]):
        raise ValueError("Contribution link does not fit its reserved slot")
    pdf = pdf[:link.start()] + value.ljust(len(link[0]), b" ") + pdf[link.end():]
    if len(pdf) != len(original):
        raise ValueError("Certificate layout length changed unexpectedly")
    if b"CERT_RECIPIENT_" in pdf or b"CERT_LINK_" in pdf:
        raise ValueError("Unfilled certificate template slot")
    return pdf


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--username", required=True)
    parser.add_argument("--pr", required=True)
    parser.add_argument("--merged-date", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.write_bytes(render(args.username, args.pr, args.merged_date))


if __name__ == "__main__":
    main()
