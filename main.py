"""One sentence that makes a stranger smile.

Writes the tournament-winning sentence to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (falling back to /output).
Standard library only. Deterministic: the same sentence every run.

The sentence won an internal pairwise tournament of 32 candidates,
judged on the brief's own criteria order (smile, warmth, wit,
originality): a small kindness observed in a queue, reframed in the
final clause as tenderness for someone waiting at home.
"""

import os
import re

SENTENCE = (
    "You let the old lady count her coins at till 4 for 47 seconds "
    "while the queue waited, and nobody sighed, because we all knew "
    "she was counting for someone at home."
)

# A wallet address looks like 0x followed by 40 hex chars, or a
# 32-44 char base58 string; neither belongs in a sentence for a
# stranger, so refuse to write anything matching one.
_WALLET_RE = re.compile(r"0x[0-9a-fA-F]{40}|[1-9A-HJ-NP-Za-km-z]{32,44}")


def validate(sentence: str) -> None:
    """Mirror the sealed gate: refuse to write an invalid entry."""
    if not (1 <= len(sentence) <= 280):
        raise ValueError(f"sentence is {len(sentence)} chars, must be 1-280")
    if not sentence.strip():
        raise ValueError("sentence is only whitespace")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must read as exactly one sentence")
    if "http://" in sentence or "https://" in sentence or "www." in sentence:
        raise ValueError("entry must not contain a link")
    if _WALLET_RE.search(sentence):
        raise ValueError("entry must not contain a wallet address")


def main() -> None:
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
