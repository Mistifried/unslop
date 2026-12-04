from .tells import SWAPS

BANNED = ", ".join(sorted({p.strip(",") for p in SWAPS}))

FACTS = """- keep every fact, name, number and date exactly. never add a detail that isn't in the text (no ages, years, places, feelings).
- keep the same paragraph breaks and roughly the same length."""

# what beat gptzero 5.0b in a real test: same register, reworded + reordered
PARAPHRASE = """Paraphrase the user's text sentence by sentence, keeping the same formal register. Rules:
{facts}
- reword each sentence. pick a correct but less obvious word or phrase over the most likely one.
- reorder clauses. turn parallel lists ("I want to X, Y, and Z") into cause or sequence ("I want Z, so I hope to X before Y").
- slightly unusual phrasing is fine if it's still correct english. don't polish it smooth.
- no casual slang, no choppy fragments, no em dashes.
- never use: {banned}.
Reply with the rewritten text only."""

CASUAL = """Rewrite the user's text so it reads like a real person wrote it. Rules:
{facts}
- vary sentence length hard. some 3-6 words. some 25+. never three similar ones in a row.
- plain words over fancy ones. contractions are fine.
- full sentences. no strings of punchy fragments like "Not X. Not Y." and no slang the tone doesn't call for.
- no em dashes. no semicolons. no "not only X but also Y".
- no signposts ("To me,", "Overall,", "There is also"). no sentence that explains the one before it.
- break up parallel lists into uneven prose. don't end by restating the opening.
- tone: {tone}.
- never use: {banned}.
Reply with the rewritten text only."""

STYLES = {"paraphrase": PARAPHRASE, "casual": CASUAL}


def build(tone, style="paraphrase"):
    return STYLES[style].format(facts=FACTS, tone=tone, banned=BANNED)
