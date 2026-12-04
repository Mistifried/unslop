# run: python3 -m pytest tests  (or just python3 tests/test_unslop.py)
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from unslop.rhythm import reshape, split_long
from unslop.rules import clean, swap_tells
from unslop.score import report

RNG = lambda: random.Random(1)


def test_swaps_and_drops():
    assert swap_tells("We utilize AI.") == "We use AI."
    assert swap_tells("It is important to note that cats nap.") == "Cats nap."


def test_kills_dashes_and_wrappers():
    out = clean("Sure! AI is fast — really fast. I hope this helps!", RNG())
    assert "—" not in out and not out.startswith("Sure") and "hope" not in out


def test_splits_long_sentence():
    s = "word " * 20 + "here, but it " + "more " * 15 + "end."
    assert len(split_long(s, random.Random(1))) == 2


def test_no_split_inside_lists():
    s = "Models are big, which makes them hard to run on drones, sensors, and vehicles where links are weak and calls happen fast in real time."
    assert split_long(s, random.Random(1)) == [s]


def test_dash_before_clause_becomes_period():
    assert clean("A personal side — I grew up here.", RNG()) == "A personal side. I grew up here."
    assert clean("It is fast — really fast.", RNG()) == "It's fast, really fast."


def test_keeps_line_breaks():
    assert reshape("# title\n\nline one.", RNG()).startswith("# title\n\n")


def test_score_drops_on_sample():
    text = (Path(__file__).parents[1] / "examples" / "slop.txt").read_text()
    from unslop import unslop
    assert report(unslop(text, seed=1))["slop"] < report(text)["slop"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("ok")
