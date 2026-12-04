# how the paid humanizers work

None of them is magic. Each one is a paraphraser pointed at whatever detectors measure.

**What detectors look at** (GPTZero says so publicly):
- **perplexity**: how predictable each next word is to a language model. Models pick likely words, so their text has low perplexity.
- **burstiness**: how much sentence length and structure vary. Models write sentences of nearly the same length. People don't.
- **tell words**: delve, tapestry, pivotal, moreover, "it's important to note", em dashes everywhere, and wrapper lines like "Certainly!" or "I hope this helps".
- newer detectors are also trained classifiers. They learn the overall style, but they lean on the same signals.

**What the paid tools actually do**:
1. Run an LLM paraphrase, either fine-tuned or heavily prompted, at high temperature so it picks less likely words. That raises perplexity.
2. Force sentence-length variance and break up repeated structure. That raises burstiness.
3. Swap and ban the tell vocabulary, and add contractions and plainer words.
4. Score the result against a detector and rewrite again until it passes.
5. The sketchy ones also slip in homoglyphs (a Cyrillic "а" in place of "a") or zero-width characters. Those break copy-paste and search, and newer detectors flag them. unslop doesn't do this on purpose.

**What unslop does**: steps 1 to 4 in the open. `rules.py` and `tells.py` handle the vocab, `rhythm.py` handles burstiness, `llm.py` and `prompt.py` do the rewrite, and `score.py` is the scoring loop. The slop score is a rough heuristic, not a detector. Check the real ones yourself.

Detectors also wrongly flag a lot of human writing, especially from non-native English speakers. That's half the reason this repo exists.

## test log

I tested this on a ~900 word personal essay with GPTZero model 5.0b, Dec 2026.

| version | gptzero |
|---|---|
| original | 100% AI generated |
| offline pass (contractions, sentence splits) | 100% AI generated |
| formal paraphrase (reword + reorder, lists turned into cause/sequence) | 1% AI, 99% mixed ("AI polished") |

What worked was staying formal, rewording every sentence and reordering clauses. Going casual and choppy didn't work.
