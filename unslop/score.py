# rough slop meter, NOT a detector, just tracks the stuff detectors look at
import re
import statistics

from .rhythm import sentences, word_count
from .tells import CONTRACTIONS, OVERWROUGHT, SIGNPOSTS, SWAPS

PPL_MODEL = "gpt2"


def burstiness(text):
    lens = [word_count(s) for p in text.split("\n") for s in sentences(p) if s]
    if len(lens) < 2:
        return 0.0
    return statistics.pstdev(lens) / statistics.mean(lens)


def count_hits(text, phrases):
    return sum(len(re.findall(r"\b" + re.escape(p) + r"(?!\w)", text, re.I)) for p in phrases)


def structure_hits(text):
    # signposts plus "a, b, c, and d" style lists
    signs = sum(len(re.findall(p, text, re.I)) for p in SIGNPOSTS)
    lists = len(re.findall(r"(\w+[^,.]{0,40}, ){2,}(and|or) ", text))
    return signs + lists


def report(text):
    words = max(len(text.split()), 1)
    per100 = lambda n: round(n * 100 / words, 2)
    shorts = {v for v in CONTRACTIONS.values()}
    r = {
        "words": words,
        "burstiness": round(burstiness(text), 3),
        "tells_per_100": per100(count_hits(text, list(SWAPS) + OVERWROUGHT)),
        "dashes_per_100": per100(text.count("—")),
        "contractions_per_100": per100(count_hits(text, shorts)),
        "structure_per_100": per100(structure_hits(text)),
    }
    r["slop"] = slop(r)
    return r


def slop(r):
    # change later, weights are eyeballed
    s = min(r["tells_per_100"] * 15, 40)
    s += max(0.0, 0.5 - r["burstiness"]) / 0.5 * 30
    s += min(r["dashes_per_100"] * 10, 15)
    s += min(r["structure_per_100"] * 12, 30)
    if r["words"] > 80 and r["contractions_per_100"] == 0:
        s += 15
    return round(min(s, 100))


def perplexity(text):
    # optional, needs torch + transformers. lower = more model-ish
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(PPL_MODEL)
    model = AutoModelForCausalLM.from_pretrained(PPL_MODEL)
    ids = tok(text, return_tensors="pt", truncation=True, max_length=1024).input_ids
    with torch.no_grad():
        loss = model(ids, labels=ids).loss
    return round(float(torch.exp(loss)), 1)
