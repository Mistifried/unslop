import random

from .rhythm import reshape
from .rules import clean
from .score import report

TARGET = 20  # stop rewriting once slop score is this low
TONE = "natural and clear, like a thoughtful person writing"


def polish(text, rng):
    return reshape(clean(text, rng), rng)


def unslop(text, seed=None, llm=False, passes=2, tone=None, model=None, style="paraphrase"):
    rng = random.Random(seed)
    if not llm:
        return polish(text, rng)

    from .llm import MODEL, rewrite
    best = None
    for _ in range(passes):
        text = polish(rewrite(text, tone or TONE, model or MODEL, style), rng)
        if best is None or report(text)["slop"] < report(best)["slop"]:
            best = text
        if report(best)["slop"] <= TARGET:
            break
    return best
