#!/usr/bin/env python3
"""Turn the exported ADAMS rows (TSV, one address per line, as script C returns them)
into old-adams-addresses.csv and .md, print checksums (to compare with script D) and a report.

Usage: python3 write_export.py rows.tsv ~/Documents/Whereabouts
Only reads the TSV and writes two files into the output folder. No network.
"""
import csv, hashlib, re, sys
from collections import Counter
from pathlib import Path

COLS = ["Label", "Address 1", "Address 2", "City", "Region", "Postcode", "Country", "Phone 1", "Phone 2", "Description"]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = Path(sys.argv[1]).expanduser(), Path(sys.argv[2]).expanduser()
    lines = [l for l in src.read_text(encoding="utf-8").split("\n") if l.strip()]
    rows = [l.split("\t") for l in lines]
    sums = [hashlib.sha256(l.encode("utf-8")).hexdigest()[:8] for l in lines]

    bad = [i for i, r in enumerate(rows) if len(r) != len(COLS) or r[0] == "ERROR"]
    trunc = [i for i, l in enumerate(lines) if "[TRUNCATED]" in l]

    out.mkdir(parents=True, exist_ok=True)
    with open(out / "old-adams-addresses.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(COLS)
        w.writerows(r + [""] * (len(COLS) - len(r)) for r in rows)
    esc = lambda s: s.replace("|", "\\|")
    md = ["| # | " + " | ".join(COLS) + " |", "|" + "---|" * (len(COLS) + 1)]
    md += [f"| {i + 1} | " + " | ".join(esc(x) for x in r + [""] * (len(COLS) - len(r))) + " |" for i, r in enumerate(rows)]
    (out / "old-adams-addresses.md").write_text("# Old ADAMS addresses\n\n" + "\n".join(md) + "\n", encoding="utf-8")

    key = Counter("\t".join(r[1:7]).lower() for r in rows)
    dups = [i + 1 for i, r in enumerate(rows) if key["\t".join(r[1:7]).lower()] > 1]
    empty = {c: [i + 1 for i, r in enumerate(rows) if len(r) == len(COLS) and not r[COLS.index(c)]]
             for c in ("City", "Postcode", "Country")}
    # near-duplicates: same postcode and similar street (lower case, no punctuation; house number must match)
    norm = lambda a: re.sub(r"[^a-z0-9 ]", " ", a.lower()).split()
    near = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i], rows[j]
            if len(a) != len(COLS) or len(b) != len(COLS) or not a[5].strip() or a[5].strip() != b[5].strip():
                continue
            if i + 1 in dups and j + 1 in dups and key["\t".join(a[1:7]).lower()] > 1 and "\t".join(a[1:7]).lower() == "\t".join(b[1:7]).lower():
                continue  # already an exact duplicate
            wa, wb = set(norm(a[1])), set(norm(b[1]))
            na, nb = {w for w in wa if w.isdigit()}, {w for w in wb if w.isdigit()}
            words_a, words_b = wa - na, wb - nb
            if na == nb and words_a and words_b and len(words_a & words_b) / min(len(words_a), len(words_b)) >= 0.5:
                near.append(f"{i + 1}~{j + 1}")
    dots = [i + 1 for i, l in enumerate(lines) if "..." in l or "…" in l]

    print("checksums:", " ".join(sums))
    print(f"rows: {len(rows)}")
    print("wrong column count or ERROR (fix before reporting):", [i + 1 for i in bad] or "none")
    print("contains [TRUNCATED] (re-read one by one):", [i + 1 for i in trunc] or "none")
    print("same address as another row:", dups or "none")
    print("possible duplicates (same postcode, similar street; only a hint):", near or "none")
    for c, v in empty.items():
        print(f"empty {c}:", v or "none")
    print('contains "...":', dots or "none")
    print("written:", out / "old-adams-addresses.csv", "and", out / "old-adams-addresses.md")


if __name__ == "__main__":
    main()
