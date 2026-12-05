# words and phrases that scream "a model wrote this"
# kinda eyeballed from a lot of chatgpt output, add more as you find them

# phrase -> plainer swap ("" means just drop it)
SWAPS = {
    "it is important to note that": "",
    "it's important to note that": "",
    "it is worth noting that": "",
    "it's worth noting that": "",
    "in today's fast-paced world,": "",
    "in today's digital age,": "",
    "in the ever-evolving world of": "in",
    "in the realm of": "in",
    "when it comes to": "with",
    "ultimately,": "",
    "in conclusion,": "so,",
    "in summary,": "so,",
    "furthermore,": "also,",
    "moreover,": "plus,",
    "additionally,": "also,",
    "consequently,": "so",
    "nevertheless,": "still,",
    "delve into": "dig into",
    "delves into": "digs into",
    "delving into": "digging into",
    "utilize": "use",
    "utilizes": "uses",
    "utilizing": "using",
    "leverage": "use",
    "leverages": "uses",
    "leveraging": "using",
    "facilitate": "help",
    "facilitates": "helps",
    "commence": "start",
    "a plethora of": "plenty of",
    "a myriad of": "tons of",
    "myriad": "countless",
    "in order to": "to",
    "due to the fact that": "because",
    "a rich tapestry of": "a mix of",
    "tapestry": "mix",
    "a testament to": "proof of",
    "pivotal": "key",
    "paramount": "huge",
    "seamless": "smooth",
    "seamlessly": "smoothly",
    "intricate": "tricky",
    "multifaceted": "complicated",
    "navigate the complexities of": "deal with",
    "navigating the complexities of": "dealing with",
    "plays a crucial role in": "matters a lot for",
    "plays a vital role in": "matters a lot for",
    "plays a pivotal role in": "matters a lot for",
    "embark on": "start",
    "embarking on": "starting",
    "foster": "build",
    "fosters": "builds",
    "underscores": "shows",
    "showcases": "shows",
    "bolster": "boost",
    "comprehensive": "full",
    "vibrant": "lively",
    "unlock the potential of": "get more out of",
    "harness the power of": "use",
    "game-changer": "big deal",
    "stands as": "is",
    "serves as": "is",
}

# only contract when another word follows, so "as it is." stays put
CONTRACTIONS = {
    "do not": "don't",
    "does not": "doesn't",
    "did not": "didn't",
    "is not": "isn't",
    "are not": "aren't",
    "was not": "wasn't",
    "were not": "weren't",
    "cannot": "can't",
    "can not": "can't",
    "will not": "won't",
    "would not": "wouldn't",
    "should not": "shouldn't",
    "could not": "couldn't",
    "have not": "haven't",
    "has not": "hasn't",
    "it is": "it's",
    "that is": "that's",
    "there is": "there's",
    "I am": "I'm",
    "you are": "you're",
    "we are": "we're",
    "they are": "they're",
    "let us": "let's",
}

# chatbot wrapper junk at the start / end of a reply
OPENERS = r"^(certainly|absolutely|of course|sure|great question)[!.,]\s*"
CLOSERS = r"\s*(I )?(hope (this|that) help(s|ed)[^.!?]*|let me know if you[^.!?]*)[.!?]?\s*$"

# words a merged 2nd sentence can start with and still get lowercased safely
MERGE_STARTERS = {
    "the", "this", "that", "these", "those", "it", "its", "they", "we",
    "you", "there", "he", "she", "some", "most", "many", "a", "an", "our",
}

# words that usually open a fresh clause, so splitting before them is safe
SUBJECTS = {
    "i", "my", "it", "its", "that", "this", "they", "we", "he", "she",
    "there", "the", "you", "our", "these", "those",
}

# structure tells: signposts and wrap-up lines detectors key on
SIGNPOSTS = [
    r"\bto me, ", r"\boverall, ", r"\bthere (is|'s) also ", r"\bin return, ",
    r"\b(that|this) (taught|showed) me\b", r"\bthis shows\b", r"\bin short, ",
]

# thesaurus words small models reach for when told to "reword"
OVERWROUGHT = [
    "revel", "reveled", "trajectory", "vocation", "consequential", "tangible",
    "meticulous", "meticulously", "profound", "profoundly", "invaluable",
    "endeavor", "endeavors", "cultivate", "cultivating", "unwavering",
    "burgeoning", "esteemed", "elucidate", "commendable", "aforementioned",
    "henceforth", "swiftly", "thereby", "whilst", "amidst", "a testament",
    "indelible", "nuanced", "holistic", "synergy", "paradigm",
]
