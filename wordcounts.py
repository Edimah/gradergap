import csv

with open("raw_answers.csv", newline="") as f:
    rows = list(csv.DictReader(f))

words = {(r["q"], r["condition"]): r["words"] for r in rows}
qs = sorted({r["q"] for r in rows}, key=int)

with open("wordcounts.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["q", "plain_words", "reviewer_words"])
    for q in qs:
        w.writerow([q, words[(q, "plain")], words[(q, "reviewer")]])
