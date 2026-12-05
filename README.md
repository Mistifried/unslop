# unslop

Free, open-source AI humanizer. It rewrites AI-sounding text so it reads like a person wrote it. It runs locally, with no paywall and no word limits.

```bash
python3 -m unslop examples/slop.txt --score            # offline rules only, zero setup
python3 -m unslop examples/slop.txt --llm --score      # + local llm rewrite (ollama, default model llama3.1)
cat essay.txt | python3 -m unslop --llm --tone "formal academic"
```

Any OpenAI-compatible endpoint works. Set `UNSLOP_BASE_URL`, `UNSLOP_MODEL` and `UNSLOP_API_KEY`. `--ppl` adds gpt2 perplexity, which needs `pip install -r requirements.txt`. [docs/how-it-works.md](docs/how-it-works.md) explains how the paid tools work and what this repo does about it.

Heads up: the offline pass alone doesn't beat GPTZero 5.x. I tested it on a real essay and it still scored 100% AI. Newer detectors judge structure (tidy lists, signposts, summary lines) more than word choice. What did work: `--llm` (default `--style paraphrase`) keeps the formal tone but rewords every sentence, reorders clauses, and turns lists into cause-and-sequence. It rewrites one paragraph at a time, tries 3 candidates (`--tries`), and throws out any that drop or invent a name or number. If every candidate breaks a fact, it keeps your paragraph and warns you. It can't catch a word whose meaning changed (profit → revenue), so still read the output.
