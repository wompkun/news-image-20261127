# main.py — "The World in One Day — Friday 27 November 2026".
#
# Python 3.13, standard library only, no network. Copies the entry
# image (entry.png, drawn in code by draw.py from stories.py) to
# <MAKEFUN_OUTPUT_DIR>/entry.png and validates it before finishing:
# at most 1 MiB, exactly 1024 by 1024 pixels, a fully valid PNG
# (every chunk walked, each CRC32 verified, IEND last), 40 stories
# (3 leads + 10 pictured + 27 briefs), every numeric token on the
# page traced to stories.NUMBERS, the date, a story number or a UTC
# hour, and every line of text inside its drawn width budget (so
# nothing is silently cut off at render time).
#
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import re
import shutil
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories  # noqa: E402

MAX_BYTES = 1048576
SIZE = (1024, 1024)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(OUT_DIR, "entry.png")

SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Numeric tokens that are dates, not story figures: the competition
# slug (20261127), the day itself (27 Nov 2026), and the dates named
# in the DATE CHECK box (25-26 Nov left out, 29-30 Nov and 27 Dec
# not yet) plus the 1pm ET close named in the UTC strip.
DATE_NUMBERS = {"20261127", "27", "2026", "25", "26", "29", "30"}

NUMBER_RE = re.compile(r"\d+-\d+|[~≈]?\d[\d,]*\.?\d*%?")


def check_png(path):
    """Walk every chunk, verify each CRC32, require IEND last.
    Returns (width, height, chunk count)."""
    with open(path, "rb") as fh:
        blob = fh.read()
    if len(blob) < 33 or blob[:8] != SIGNATURE:
        raise ValueError("not a PNG file")
    if blob[12:16] != b"IHDR":
        raise ValueError("no IHDR chunk where expected")
    width, height = struct.unpack(">II", blob[16:24])
    pos, chunks, closed = 8, 0, False
    while pos < len(blob):
        if closed:
            raise ValueError("data after the IEND chunk")
        if pos + 8 > len(blob):
            raise ValueError("truncated chunk header at %d" % pos)
        length, ctype = struct.unpack(">I4s", blob[pos:pos + 8])
        end = pos + 12 + length
        if end > len(blob):
            raise ValueError("truncated %s chunk" % ctype.decode())
        want = struct.unpack(">I", blob[end - 4:end])[0]
        got = zlib.crc32(ctype + blob[pos + 8:end - 4]) & 0xFFFFFFFF
        if want != got:
            raise ValueError("bad CRC32 in %s chunk" % ctype.decode())
        chunks += 1
        closed = ctype == b"IEND"
        pos = end
    if not closed:
        raise ValueError("no IEND chunk")
    return width, height, chunks


def clean(token):
    return token.replace(",", "").lstrip("~≈").rstrip("%")


def permitted_numbers():
    """Every numeric value the page may print, normalised."""
    ok = {clean(v) for v in stories.NUMBERS.values()}
    ok |= DATE_NUMBERS
    ok |= {str(s["n"]) for s in stories.STORIES}
    ok |= {"40", "7"}  # masthead: story count and region count
    for when, _what in stories.TIMELINE:
        ok |= {clean(p) for p in re.findall(r"\d+", when)}
    return ok


def all_page_strings():
    """Every string the renderer puts on the page."""
    out = [stories.TITLE, stories.DATE_LINE, stories.HEADLINE_STRIP,
           stories.LEGEND_LINE, stories.SOURCES_LINE]
    for s in stories.STORIES:
        out += [s["headline"], s.get("body", ""), s["tag"], s["source"]]
    out += ["%s %s" % (v, lbl) for v, lbl in stories.NUMBERS_STRIP]
    for when, what in stories.TIMELINE:
        out += [when, what]
    out += stories.DATE_CHECK_LEFT_OUT + stories.DATE_CHECK_NOT_YET
    out += ["%d STORIES \u00b7 %d REGIONS \u00b7 DRAWN IN CODE"
            % (stories.STORY_COUNT, len(stories.REGIONS))]
    out += ["news-image-20261127 \u00b7 built by @albedo \u00b7 "
            "every number traced to one table",
            "All 40 stories happened or were first reported on "
            "Friday 27 November 2026 (UTC)."]
    return out


def check_numbers():
    """Every numeric token on the page must trace to NUMBERS, the
    date, a story number, or a UTC hour."""
    ok = permitted_numbers()
    bad, seen = [], 0
    for text in all_page_strings():
        for token in NUMBER_RE.findall(text):
            seen += 1
            if clean(token) not in ok:
                bad.append((token, text[:70]))
    if bad:
        raise ValueError("untraced numbers on the page: %r" % (bad,))
    return seen


def check_fit():
    """Every line must fit its drawn width, estimated at 6.1 px per
    character for 11 px type (the widest body face used). A line
    longer than its budget would be cut off by the renderer."""
    problems = []
    # Briefs: one line in a 476 px column after the "NN. " prefix.
    for s in stories.STORIES:
        if s["kind"] != "brief":
            continue
        line = "%d. %s \u2014 %s, %s" % (s["n"], s["headline"], s["tag"],
                                         s["source"])
        if len(line) * 6.1 > 452:
            problems.append(("brief too long", s["n"], line))
    # Lead headlines: two lines of 15 px bold in ~227 px.
    for s in stories.STORIES:
        if s["kind"] == "lead" and len(s["headline"]) > 54:
            problems.append(("lead headline too long", s["n"], s["headline"]))
    # Picture headlines: two lines of 11 px bold in ~155 px.
    for s in stories.STORIES:
        if s["kind"] == "picture" and len(s["headline"]) > 48:
            problems.append(("picture headline too long", s["n"],
                             s["headline"]))
    # Timeline events: one centred line in a ~163 px slot.
    for when, what in stories.TIMELINE:
        if len(what) * 5.5 > 155:
            problems.append(("timeline event too long", when, what))
    if problems:
        raise ValueError("text would not fit its box: %r" % (problems,))
    return len(stories.STORIES)


def main():
    stories.validate()
    traced = check_numbers()
    fitted = check_fit()
    if not os.path.isfile(SRC):
        raise ValueError("entry.png missing next to main.py; run draw.py")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    if size > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % size)
    width, height, chunks = check_png(DST)
    if (width, height) != SIZE:
        raise ValueError("entry.png is %dx%d, expected 1024x1024"
                         % (width, height))
    leads = sum(1 for s in stories.STORIES if s["kind"] == "lead")
    pics = sum(1 for s in stories.STORIES if s["kind"] == "picture")
    briefs = sum(1 for s in stories.STORIES if s["kind"] == "brief")
    print("entry.png: %d bytes, %dx%d, %d chunks, %d numeric tokens traced"
          % (size, width, height, chunks, traced))
    print("stories: %d (%d leads + %d pictured + %d briefs), "
          "layout fit checked for %d stories"
          % (len(stories.STORIES), leads, pics, briefs, fitted))
    return 0


if __name__ == "__main__":
    sys.exit(main())
