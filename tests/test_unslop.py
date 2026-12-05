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


PAR = "I joined NASA's MUREP program in Summer 2025 and flew drones to collect air quality data for public databases."


def test_facts_catch_inventions():
    from unslop.facts import check
    assert "added 8" in check(PAR, PAR.replace("I joined", "At eight, I joined"))
    assert "added U.S" in check(PAR, PAR.replace("NASA's", "the U.S. NASA's"))
    assert "dropped MUREP" in check(PAR, PAR.replace("MUREP ", ""))
    assert "dropped 2025" in check(PAR, PAR.replace("2025", "2024").replace("2024", "last year"))


def test_facts_allow_rewording():
    from unslop.facts import check
    good = "In Summer 2025 I flew drones for NASA's MUREP program, gathering air quality data that went to public databases."
    assert check(PAR, good) == []


def _fake(outs):
    it = iter(outs)
    return lambda par: next(it)


def test_picks_candidate_that_keeps_facts():
    from unslop import unslop
    bad = "When I was eight, I joined NASA's MUREP program in Summer 2025 to fly drones."
    good = "In Summer 2025 I flew drones for NASA's MUREP program, gathering air quality data that went to public databases."
    assert unslop(PAR, llm=True, tries=2, seed=1, write=_fake([bad, good])) == good


def test_falls_back_when_all_break_facts():
    from unslop import unslop
    bad = "When I was eight, I flew drones for NASA in 2025."
    assert unslop(PAR, llm=True, tries=2, seed=1, write=_fake([bad, bad])) == PAR


def test_prefers_real_rewording_over_copy():
    from unslop import unslop
    good = "In Summer 2025 I flew drones for NASA's MUREP program, gathering air quality data that went to public databases."
    assert unslop(PAR, llm=True, tries=2, seed=1, write=_fake([PAR, good])) == good


def test_rewrites_each_paragraph_alone():
    from unslop import unslop
    seen = []
    write = lambda par: seen.append(par) or par
    unslop(PAR + "\n\n" + PAR, llm=True, tries=1, seed=1, write=write)
    assert seen == [PAR, PAR]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("ok")
