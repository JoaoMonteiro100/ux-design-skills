#!/usr/bin/env python3
"""
Readability scorer (Flesch Reading Ease + Flesch-Kincaid Grade Level).

Plain language is an accessibility concern (WCAG 3.1.5 Reading Level, and
cognitive accessibility generally). Models estimate reading level unreliably;
this computes it deterministically from the text's sentence, word, and syllable
counts.

  Flesch Reading Ease  = 206.835 - 1.015*(words/sentences) - 84.6*(syllables/words)
      90-100 very easy ... 60-70 plain English ... 30-50 difficult ... 0-30 very hard
  Flesch-Kincaid Grade = 0.39*(words/sentences) + 11.8*(syllables/words) - 15.59
      ~ US school grade level needed to read it

Syllable counting is heuristic (vowel-group based), so treat the output as a
close estimate, not an exact linguistic count.

Usage:
    python readability.py "Your text here."
    python readability.py < file.txt
    echo "some text" | python readability.py
"""
import re
import sys


def count_syllables(word):
    word = word.lower()
    word = re.sub(r"[^a-z]", "", word)
    if not word:
        return 0
    groups = re.findall(r"[aeiouy]+", word)
    n = len(groups)
    if word.endswith("e") and not word.endswith(("le", "ce", "ge")):
        n -= 1
    return max(1, n)


def analyze(text):
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text)
    n_sent = max(1, len(sentences))
    n_word = max(1, len(words))
    n_syll = sum(count_syllables(w) for w in words)
    wps = n_word / n_sent
    spw = n_syll / n_word
    ease = 206.835 - 1.015 * wps - 84.6 * spw
    grade = 0.39 * wps - 15.59 + 11.8 * spw
    return {
        "sentences": len(sentences), "words": len(words), "syllables": n_syll,
        "words_per_sentence": wps, "syllables_per_word": spw,
        "reading_ease": ease, "grade_level": grade,
    }


def ease_label(e):
    for cut, label in [(90, "very easy"), (80, "easy"), (70, "fairly easy"),
                       (60, "plain English"), (50, "fairly difficult"),
                       (30, "difficult")]:
        if e >= cut:
            return label
    return "very difficult"


def main():
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
    else:
        text = sys.stdin.read()
    if not text.strip():
        print(__doc__)
        return 2
    a = analyze(text)
    print(f"sentences: {a['sentences']}   words: {a['words']}   "
          f"syllables: {a['syllables']}")
    print(f"words/sentence: {a['words_per_sentence']:.1f}   "
          f"syllables/word: {a['syllables_per_word']:.2f}\n")
    print(f"Flesch Reading Ease : {a['reading_ease']:.1f}  ({ease_label(a['reading_ease'])})")
    print(f"Flesch-Kincaid Grade: {a['grade_level']:.1f}  "
          f"(~US grade {max(0, round(a['grade_level']))})")
    print("\nFor broad audiences aim for Reading Ease >= 60 (grade <= 8). "
          "Higher grades exclude readers with lower literacy or cognitive load limits.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
