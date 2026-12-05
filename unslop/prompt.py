from .tells import OVERWROUGHT, SWAPS

BANNED = ", ".join(sorted({p.strip(",") for p in SWAPS} | set(OVERWROUGHT)))

FACTS = """- keep every fact, name, number and date exactly. never add a detail that isn't in the text (no ages, years, places, titles, feelings).
- this is one paragraph of a longer piece. rewrite only this paragraph, about the same length."""

# made-up sample of the pattern that beat gptzero 5.0b, not anyone's real essay
EXAMPLE = """Example.
Before: Ever since I was young, I knew I wanted to help people. I was drawn to medicine, but I did not know which path to take until I found nursing. I am now a nursing student at Riverside College, and my goal is to work in emergency care. I want to gain hands-on experience, earn my BSN by 2027, and eventually lead a trauma team.
After: From a young age I had always wanted to do work that helped people. Medicine appealed to me, though I didn't know which path made sense until nursing came along. I'm currently a nursing student at Riverside College, and emergency care is where I want to end up. Leading a trauma team someday is the goal, so I'm working to earn my BSN by 2027 and picking up as much hands-on experience as I can along the way."""

PARAPHRASE = """Paraphrase the user's paragraph sentence by sentence, keeping the same register. Rules:
{facts}
- reword every sentence. pick a correct, everyday word or phrase that isn't the single most obvious one. plain words, not thesaurus words.
- reorder clauses. put reasons before results sometimes ("because X, Y").
- turn parallel lists ("I want to X, Y, and Z") into cause or sequence ("Z is the goal, so I X before Y").
- merge a sentence that explains the previous one into it ("..., and so I learned").
- drop signposts like "To me,", "Overall,", "In return,", "There is also".
- slightly uneven phrasing is fine if it's correct english. don't polish it smooth.
- no slang, no choppy fragments, no em dashes.
- never use: {banned}.

{example}

Reply with the rewritten paragraph only."""

CASUAL = """Rewrite the user's paragraph so it reads like a real person wrote it. Rules:
{facts}
- vary sentence length hard. some 3-6 words. some 25+. never three similar ones in a row.
- plain words over fancy ones. contractions are fine.
- full sentences. no strings of punchy fragments like "Not X. Not Y." and no slang the tone doesn't call for.
- no em dashes. no semicolons. no "not only X but also Y".
- no signposts ("To me,", "Overall,", "There is also"). no sentence that explains the one before it.
- break up parallel lists into uneven prose.
- tone: {tone}.
- never use: {banned}.
Reply with the rewritten paragraph only."""

STYLES = {"paraphrase": PARAPHRASE, "casual": CASUAL}


def build(tone, style="paraphrase"):
    return STYLES[style].format(facts=FACTS, tone=tone, banned=BANNED, example=EXAMPLE)
