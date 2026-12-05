import argparse
import json
import sys

from .pipeline import unslop
from .score import perplexity, report


def args():
    p = argparse.ArgumentParser(prog="unslop", description="make ai text read like a person wrote it")
    p.add_argument("file", nargs="?", help="input file, stdin if left out")
    p.add_argument("--llm", action="store_true", help="do an llm rewrite first (ollama by default)")
    p.add_argument("--model", help="model name for --llm")
    p.add_argument("--style", default="paraphrase", choices=["paraphrase", "casual"], help="llm rewrite style")
    p.add_argument("--tone", help="e.g. 'formal academic', 'casual blog'")
    p.add_argument("--tries", type=int, default=3, help="llm candidates per paragraph, best one wins")
    p.add_argument("--seed", type=int, help="seed for repeatable output")
    p.add_argument("--score", action="store_true", help="print before/after scores to stderr")
    p.add_argument("--ppl", action="store_true", help="add gpt2 perplexity to scores (needs torch)")
    p.add_argument("--only-score", action="store_true", help="just score the text, no rewrite")
    return p.parse_args()


def show(label, text, ppl):
    r = report(text)
    if ppl:
        r["perplexity"] = perplexity(text)
    print(label, json.dumps(r), file=sys.stderr)


def main():
    a = args()
    text = open(a.file).read() if a.file else sys.stdin.read()
    if a.only_score:
        return show("score", text, a.ppl)
    if a.score:
        show("before", text, a.ppl)
    out = unslop(text, seed=a.seed, llm=a.llm, tries=a.tries, tone=a.tone, model=a.model, style=a.style)
    print(out)
    if a.score:
        show("after ", out, a.ppl)


if __name__ == "__main__":
    main()
