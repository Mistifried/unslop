# burstiness pass: models write same-length sentences, people don't
import re

from .tells import MERGE_STARTERS, SUBJECTS

SPLIT_AT = 28      # words, long enough to chop
MERGE_UNDER = 11   # words, short enough to glue
SPLIT_RATE = 0.7
MERGE_RATE = 0.35
JOINTS = [", but ", ", and ", ", so ", "; "]

SENT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"'])")


def sentences(par):
    return [s for s in SENT_RE.split(par.strip()) if s]


def word_count(s):
    return len(s.split())


def _best_joint(sent):
    mid = len(sent) / 2
    hits = [(abs(m.start() - mid), m) for j in JOINTS for m in re.finditer(re.escape(j), sent)]
    # only split where a new clause starts, not inside "x, y, and z"
    hits = [h for h in hits if _next_word(sent, h[1].end()) in SUBJECTS]
    if not hits:
        return None
    return min(hits, key=lambda h: h[0])[1]


def _next_word(sent, i):
    rest = sent[i:].split()
    return rest[0].lower().strip(",.") if rest else ""


def split_long(sent, rng):
    if word_count(sent) < SPLIT_AT or rng.random() > SPLIT_RATE:
        return [sent]
    m = _best_joint(sent)
    if not m:
        return [sent]
    left = sent[:m.start()].rstrip(",;") + "."
    word = m.group(0).strip(" ,;")
    right = sent[m.end():]
    right = (word.capitalize() + " " + right) if word else right[:1].upper() + right[1:]
    return [left, right]


def _can_merge(a, b):
    first = b.split()[0].lower() if b.split() else ""
    short = word_count(a) < MERGE_UNDER and word_count(b) < MERGE_UNDER
    return short and a.endswith(".") and first in MERGE_STARTERS


def merge_short(sents, rng):
    out = []
    for s in sents:
        if out and _can_merge(out[-1], s) and rng.random() < MERGE_RATE:
            out[-1] = out[-1][:-1] + ", and " + s[0].lower() + s[1:]
            continue
        out.append(s)
    return out


def reshape_par(par, rng):
    sents = [piece for s in sentences(par) for piece in split_long(s, rng)]
    return " ".join(merge_short(sents, rng))


def reshape(text, rng):
    # line by line so headings / bullets keep their own line
    lines = re.split(r"(\n+)", text)
    return "".join(reshape_par(l, rng) if l.strip() else l for l in lines)
