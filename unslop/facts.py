# fact guard: a rewrite has to keep every name and number and can't invent new ones
import re

# spelled numbers worth catching, skips one/two since those show up as plain words
NUM_WORDS = {w: str(i) for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()) if i >= 3}
SKIP = {"I", "I'm", "I've", "I'd", "I'll"}
TOKEN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9+&.'-]*")


def _norm(tok):
    tok = tok.rstrip(".,'-")
    return re.sub(r"'s$", "", tok)


def _starts_sentence(text, i):
    before = text[:i].rstrip(" \t\"'(")
    return not before or before[-1] in ".!?:\n"


def tokens(text):
    return [(m.start(), _norm(m.group(0))) for m in TOKEN_RE.finditer(text.replace("’", "'"))]


def names(text):
    toks = tokens(text)
    text = text.replace("’", "'")
    mid = {t for i, t in toks if t[:1].isupper() and not _starts_sentence(text, i)}
    # sentence-start words only count if they're acronyms or show up capitalized mid-sentence too
    start = {t for i, t in toks if _starts_sentence(text, i) and (t in mid or (t.isupper() and len(t) > 1))}
    return (mid | start) - SKIP


def numbers(text):
    digits = {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,.]*", text)}
    words = {NUM_WORDS[w.lower()] for w in re.findall(r"[A-Za-z]+", text) if w.lower() in NUM_WORDS}
    return digits | words


def check(orig, new):
    have_new = {t.lower() for _, t in tokens(new)}
    have_orig = {t.lower() for _, t in tokens(orig)}
    probs = ["dropped " + n for n in sorted(names(orig)) if n.lower() not in have_new]
    probs += ["added " + n for n in sorted(names(new)) if n.lower() not in have_orig]
    probs += ["dropped " + n for n in sorted(numbers(orig) - numbers(new))]
    probs += ["added " + n for n in sorted(numbers(new) - numbers(orig))]
    return probs
