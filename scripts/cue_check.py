#!/usr/bin/env python3
"""Cue check for a playable-notes question bank.

Finds answer-giveaway patterns that let a student pick the right option
without knowing the material. Standard library only.

Input: a JSON file holding a list of questions with the fields from
references/question-design.md: `id`, `q`, `o` (options) and `r` (reasons),
correct entry FIRST in each list, plus optional `m` = {o:[...], r:[...]}
aligned with `o` and `r` (first entry empty, one note per wrong entry). Other fields are ignored; questions without `o` are
skipped (free response, numeric).

Usage:
    python cue_check.py bank.json [--source DIR] [--limit 15]

--source DIR   folder of extracted source text; flags correct options copied
               word for word from it (8+ words in a row).
Exit code 1 when a bank-level check fails, so a build script can stop.
"""
import argparse
import json
import pathlib
import re
import sys
from collections import Counter

STOP = set("""a an the of to in on for and or but with by at from as is are was were be been
being that this these those it its into than then there their which what when where who how
why not no do does did can could should would will may might must has have had more most
less such only also very each other same any some all one two""".split())
ABSOLUTE = re.compile(r"\b(always|never|only|all|none|every|completely|guarantees?)\b", re.I)
ABOVE = re.compile(r"(all|none|both|neither) of the (above|these)|以上皆(是|非)", re.I)
CJK = re.compile(r"[぀-ヿ㐀-鿿]")


def length(text):
    """Visible length: CJK characters count double, so mixed text compares fairly."""
    text = str(text)
    return len(text) + len(CJK.findall(text))


def words(text):
    return {w for w in re.findall(r"[A-Za-z][A-Za-z\-]{3,}", str(text).lower()) if w not in STOP}


def norm(text):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", str(text).lower())).strip()


def longest_share(items, key, shortest=False):
    """Share of items whose correct entry (index 0) is strictly the longest (or shortest)."""
    n = hits = 0
    flagged = []
    for q in items:
        opts = q.get(key)
        if not isinstance(opts, list) or len(opts) < 2:
            continue
        if all(re.fullmatch(r"[\s\d.,+\-−×/%^()]*", str(x)) for x in opts):
            continue  # numeric options: length says nothing
        n += 1
        lens = [length(x) for x in opts]
        others = lens[1:]
        if (lens[0] < min(others)) if shortest else (lens[0] > max(others)):
            hits += 1
            ratio = lens[0] / (sum(others) / len(others) or 1)
            flagged.append((1 / ratio if shortest and ratio else ratio, q["id"]))
    flagged.sort(key=lambda t: (t[0], str(t[1])), reverse=True)
    return n, hits, flagged


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bank")
    ap.add_argument("--source")
    ap.add_argument("--limit", type=int, default=15)
    a = ap.parse_args()

    bank = json.loads(pathlib.Path(a.bank).read_text(encoding="utf-8"))
    if isinstance(bank, dict):
        bank = bank.get("questions") or bank.get("BANK") or list(bank.values())
    if not isinstance(bank, list):
        sys.exit("bank must be a JSON list of questions (or a dict with a 'questions' list)")
    for i, q in enumerate(bank):
        if isinstance(q, dict) and not q.get("id"):
            q["id"] = f"#{i} (no id)"
    items = [q for q in bank if isinstance(q, dict) and isinstance(q.get("o"), list) and len(q["o"]) >= 2]
    if not items:
        sys.exit("no multiple-choice questions found: expected `o` lists with the correct entry first")
    fail = False
    print(f"{len(items)} multiple-choice questions checked (of {len(bank)} entries)\n")

    # 1. Duplicate ids break saves and the report.
    dup = [i for i, c in Counter(q.get("id") for q in bank if isinstance(q, dict)).items() if c > 1]
    if dup:
        fail = True
        print(f"FAIL duplicate ids: {dup[:a.limit]}\n")

    # 2. Correct entry is the longest or the shortest. Chance level is 1/k; above ~1/3 a student
    # can win by length. Fixing "longest" alone tends to push writers to make it the shortest.
    for key, label, short in (("o", "answer", False), ("r", "reason", False), ("o", "answer", True), ("r", "reason", True)):
        n, hits, flagged = longest_share(items, key, short)
        if not n:
            continue
        sized = [len(q.get(key)) for q in items if isinstance(q.get(key), list) and len(q.get(key)) >= 2]
        k = round(sum(sized) / len(sized))
        share = hits / n
        bad = share > max(1 / 3, 1.25 / max(k, 1))
        fail |= bad
        word = "shortest" if short else "longest"
        print(f"{'FAIL' if bad else 'ok  '} correct {label} is the {word} in {hits}/{n} ({share:.0%}; chance about {1/max(k,1):.0%})")
        if bad:
            print("     worst (how many times " + ("shorter than" if short else "longer than") + " the mean of the others):")
            for ratio, qid in flagged[:a.limit]:
                print(f"       {qid}  x{ratio:.1f}")
        print()

    # 3. Content words shared by the stem and the correct option only.
    leaks = []
    for q in items:
        stem, opts = words(q.get("q", "")), q["o"]
        right = words(opts[0]) & stem
        for wrong in opts[1:]:
            right -= words(wrong)
        if right:
            leaks.append(f"{q['id']}: {', '.join(sorted(right))}")
    print(f"{'warn' if leaks else 'ok  '} stem words repeated only in the correct answer: {len(leaks)}")
    for line in leaks[:a.limit]:
        print("       " + line)
    print()

    # 4. Absolute words (usually in wrong options) and "all of the above".
    absolute, above = [], []
    for q in items:
        for key in ("o", "r"):
            for i, opt in enumerate(q.get(key) or []):
                if ABOVE.search(str(opt)):
                    above.append(f"{q['id']} {key}[{i}]")
                elif ABSOLUTE.search(str(opt)):
                    absolute.append((i == 0, f"{q['id']} {key}[{i}]"))
    wrong_abs = sum(1 for correct, _ in absolute if not correct)
    right_abs = len(absolute) - wrong_abs
    print(f"{'warn' if wrong_abs > 2 * max(right_abs, 1) else 'ok  '} absolute words (always/never/only/all...): "
          f"{wrong_abs} in wrong entries, {right_abs} in correct ones")
    print("       many more in wrong entries teaches 'absolute = wrong'; rephrase some, or use them in correct ones too\n")
    if above:
        fail = True
        print(f"FAIL 'all/none of the above': {above[:a.limit]}\n")

    # 5. Every wrong option and reason has a note in `m`.
    if not any("m" in q for q in items):
        print("warn no question has `m` notes: the student cannot see why a chosen wrong option is wrong\n")
    else:
        missing = []
        for q in items:
            m = q.get("m") or {}
            for key in ("o", "r"):
                opts = q.get(key) or []
                notes = (m.get(key) or []) if isinstance(m, dict) else []
                gaps = [i for i in range(1, len(opts)) if i >= len(notes) or not str(notes[i]).strip()]
                if not isinstance(m, dict):
                    gaps = ["m is not {o:[...], r:[...]}"]
                if gaps:
                    missing.append(f"{q['id']} {key}: {gaps}")
                    break
        fail |= bool(missing)
        print(f"{'FAIL' if missing else 'ok  '} wrong-option notes `m` missing: {len(missing)}")
        for line in missing[:a.limit]:
            print("       " + line)
        print()

    # 6. Correct option copied verbatim from the slides.
    if a.source:
        text = " ".join(norm(p.read_text(encoding="utf-8", errors="ignore"))
                        for p in pathlib.Path(a.source).rglob("*") if p.is_file() and p.suffix in (".txt", ".md"))
        copied = []
        for q in items:
            for key in ("o", "r"):
                opts = q.get(key) or []
                if opts and len(norm(opts[0]).split()) >= 8 and norm(opts[0]) in text:
                    copied.append(f"{q['id']} {key}[0]")
        print(f"{'warn' if copied else 'ok  '} correct entries copied word for word from the source: {len(copied)}")
        for line in copied[:a.limit]:
            print("       " + line)
        print()

    if sum(len(CJK.findall(str(q.get("q", "")))) for q in items) > len(items) * 5:
        print("note: checks 3, 4 and 6 read English words only; for a bank in Chinese or Japanese, ask a checker to look "
              "for words shared by the stem and the correct option, absolute words, and options copied from the slides.\n")
    print("Shuffle check is not done here: the data keeps the correct entry first, so confirm in the game that "
          "displayed positions are shuffled.")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
