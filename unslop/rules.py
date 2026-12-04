# offline pass: swap tell words, add contractions, kill em dashes
import re

from .tells import CLOSERS, CONTRACTIONS, OPENERS, SUBJECTS, SWAPS

CONTRACT_RATE = 0.8  # not 100%, real people are inconsistent


def match_case(src, dst):
    if dst and src[:1].isupper():
        return dst[0].upper() + dst[1:]
    return dst


def _swap_one(m, repl):
    hit, gap, nxt = m.group(1), m.group(2), m.group(3)
    if repl:
        return match_case(hit, repl) + gap + nxt
    # phrase got dropped, so the next word may now start the sentence
    if hit[:1].isupper():
        nxt = nxt.upper()
    return nxt


def swap_tells(text):
    # longest first so "a myriad of" wins over "myriad"
    for phrase in sorted(SWAPS, key=len, reverse=True):
        pat = re.compile(r"\b(" + re.escape(phrase) + r")(?!\w)(\s*)(\w?)", re.I)
        text = pat.sub(lambda m, r=SWAPS[phrase]: _swap_one(m, r), text)
    return text


def contract(text, rng, rate=CONTRACT_RATE):
    for full, short in CONTRACTIONS.items():
        pat = re.compile(r"\b" + full + r"\b(?=\s+\w)", re.I)
        pick = lambda m, s=short: match_case(m.group(0), s) if rng.random() < rate else m.group(0)
        text = pat.sub(pick, text)
    return text


def _dash(m):
    # full clause after the dash gets its own sentence, else a comma
    nxt = m.group(1)
    if nxt.lower() in SUBJECTS:
        return ". " + nxt[0].upper() + nxt[1:]
    return ", " + nxt


def kill_dashes(text):
    return re.sub(r"\s*(?:—|\s–)\s*(\w+)", _dash, text)


def strip_wrappers(text):
    text = re.sub(OPENERS, "", text.strip(), flags=re.I)
    return re.sub(CLOSERS, "", text, flags=re.I)


def tidy(text):
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r" +([,.!?;:])", r"\1", text)
    return re.sub(r",\s*,", ",", text)


def clean(text, rng):
    text = strip_wrappers(text)
    text = swap_tells(text)
    text = contract(text, rng)
    text = kill_dashes(text)
    return tidy(text)
