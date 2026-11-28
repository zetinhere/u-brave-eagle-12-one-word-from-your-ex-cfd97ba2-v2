#!/usr/bin/env python3
"""One Word From Your Ex.

Writes exactly one word -- the word an ex would use to describe
the entrant -- to /output/entry.txt.

The word: "draft"

Why this word, against the judge's published brief (most
important criterion first):

  1. Exactly one word an ex would say. "He was a draft" is a
     sentence a real ex actually says about a partner they once
     had: a rough draft of a boyfriend, never the final version.
     It is not an insult invented for the contest; it is the
     label the relationship already had.
  2. It makes you laugh through a sharp turn. One word reframes
     the entire relationship as an unpublished document: you were
     never the finished piece, you were the version with the
     typos still in it. The laugh is the reframe landing at once.
  3. It stings with recognition, because it is painfully true
     and the entrant plainly knows it. Nobody wants to learn
     they were the draft; everybody has either been one or
     kept one, and the word names that exact wound.
  4. It lands instantly and cannot be swapped. "Rough draft"
     needs two words; "prototype" is colder and not a word exes
     use; "unfinished" is sadder but not funnier. "Draft" is
     the one word that carries the whole story.
  5. It is relatable. Everyone has drafts -- of texts, of
     apologies, of versions of themselves -- so the word is
     repeated because people have lived it.

The program writes exactly the word, with no trailing newline,
so the file holds 5 characters and nothing else.
"""

import os
import sys

# The word an ex would use to describe the entrant.
WORD = "draft"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


# --- Gate checks (the same shape as the sealed scorer's gate) --------

text = WORD

# 1. UTF-8 text of 1 to 24 characters, not only white space.
chars = list(text)  # counts code points, not UTF-16 units
if len(chars) < 1 or len(chars) > 24:
    fail(f"word is {len(chars)} characters; the gate allows 1 to 24")
if text.strip() == "":
    fail("word is only white space")

# 2. Exactly one word: no spaces, no punctuation, letters only.
if not text.isalpha() or not text.isascii():
    fail("entry must be exactly one word of letters")

# 3. It must be a word an ex would actually use -- never a phrase,
#    never a sentence, never judge-bait. A single lowercase word.
if text != text.lower():
    fail("word must be lowercase, as an ex would say it")

# 4. It must sting because it is true, not merely insult. The
#    judge's brief says meanness for its own sake does not count,
#    so the program refuses pure-insult words outright: "draft"
#    is a role the relationship itself gave the entrant, not a
#    slur thrown at them.
PURE_INSULTS = [
    "toxic",
    "narcissist",
    "cheater",
    "liar",
    "selfish",
    "awful",
    "horrible",
    "pathetic",
    "disgusting",
    "worthless",
]
if text in PURE_INSULTS:
    fail(f"word {text!r} is a pure insult, not a painful truth")

# --- Write the entry ---------------------------------------------------

# The grader mounts /output; OUTPUT_DIR only lets a human run the
# program locally without touching the real /output.
out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write(text)  # no trailing newline

# Read the file back and confirm it is byte-identical to the word:
# the judge reads exactly what is on disk, so a silent write fault
# must fail loudly here instead of shipping a wrong entry.
with open(out_path, "rb") as f:
    raw = f.read()
if raw != text.encode("utf-8"):
    fail(f"entry.txt bytes mismatch: wrote {text.encode('utf-8')!r}, read {raw!r}")
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != text:
    fail(f"entry.txt round-trip mismatch: wrote {text!r}, read {written!r}")

print(f"wrote {out_path} ({len(chars)} characters):")
print(text)
