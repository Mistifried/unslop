import difflib
import random
import re
import sys

from .facts import check
from .rhythm import reshape
from .rules import clean
from .score import report

TARGET = 20        # slop score that's good enough to stop trying
MIN_CHANGE = 0.35  # under this the llm basically didn't reword anything
MIN_WORDS = 8      # headings and one-liners skip the llm
TONE = "natural and clear, like a thoughtful person writing"


def polish(text, rng):
    return reshape(clean(text, rng), rng)


def post(text, rng, style):
    # paraphrase keeps its own structure, chopping sentences fights it
    return clean(text, rng) if style == "paraphrase" else polish(text, rng)


def changed(a, b):
    return 1 - difflib.SequenceMatcher(None, a.split(), b.split()).ratio()


def rank(par, out):
    # lower is better: broken facts, then barely reworded, then slop
    return (len(check(par, out)), changed(par, out) < MIN_CHANGE, report(out)["slop"])


def best_of(par, write, tries, rng, style):
    best, best_key = None, None
    for _ in range(tries):
        out = post(write(par), rng, style)
        key = rank(par, out)
        if best_key is None or key < best_key:
            best, best_key = out, key
        if key[0] == 0 and not key[1] and key[2] <= TARGET:
            break
    return best, best_key


def rewrite_par(par, write, tries, rng, style):
    if len(par.split()) < MIN_WORDS:
        return par
    out, key = best_of(par, write, tries, rng, style)
    if key[0] == 0:
        return out
    print("unslop: kept a paragraph as-is, every rewrite broke facts (" + ", ".join(check(par, out)) + ")", file=sys.stderr)
    return post(par, rng, style)


def _llm_writer(tone, model, style):
    from .llm import MODEL, rewrite
    return lambda par: rewrite(par, tone or TONE, model or MODEL, style)


def unslop(text, seed=None, llm=False, tries=3, tone=None, model=None, style="paraphrase", write=None):
    rng = random.Random(seed)
    if not llm:
        return polish(text, rng)
    write = write or _llm_writer(tone, model, style)
    # one paragraph at a time, small models lose the plot on long inputs
    parts = re.split(r"(\n\s*\n)", text.strip())
    return "".join(p if not p.strip() else rewrite_par(p, write, tries, rng, style) for p in parts)
