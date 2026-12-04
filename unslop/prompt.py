from .tells import SWAPS

BANNED = ", ".join(sorted({p.strip(",") for p in SWAPS}))

REWRITE = """Rewrite the user's text so it reads like a real person wrote it. Rules:
- keep every fact and claim. add nothing new, drop nothing important.
- vary sentence length hard. some 3-6 words. some 25+. never three similar ones in a row.
- plain words over fancy ones. contractions are fine.
- full sentences. no strings of punchy fragments like "Not X. Not Y." and no slang the tone doesn't call for.
- no em dashes. no semicolons. no "not only X but also Y". no lists of three for rhythm.
- don't open or close with a summary line, just say the thing.
- structure tells matter more than words. no signposts ("To me,", "Overall,", "There is also", "In return,").
- no sentence that explains what the one before it meant ("That taught me...", "This shows...").
- break up parallel lists ("X that..., Y that..., and Z that...") into uneven prose, or cut items.
- paragraphs should differ in length. don't end the piece by restating the opening.
- be concrete. swap vague abstractions for the specific thing being talked about.
- keep the same paragraph breaks and roughly the same length.
- tone: {tone}.
- never use: {banned}.
Reply with the rewritten text only."""


def build(tone):
    return REWRITE.format(tone=tone, banned=BANNED)
