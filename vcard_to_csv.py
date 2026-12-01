#!/usr/bin/env python3
"""Convert an Apple Contacts vCard export (.vcf) into contacts.csv for the
address-labels.html page.

Only contacts that have a postal address are kept. Runs locally; nothing is sent anywhere.

Usage:  python3 vcard_to_csv.py ~/Downloads/contacts.vcf [names.txt]
        names.txt (optional): one name per line; only those contacts are kept.
Output: contacts.csv next to this script
"""
import csv, re, sys
from pathlib import Path

HEADER = ["Name", "Address1", "Address2", "City", "State", "ZIP", "Country", "Group", "Include"]

def unescape(v):
    return re.sub(r"\\([\\;,nN])", lambda m: "\n" if m.group(1) in "nN" else m.group(1), v)

def split_unescaped(v, sep=";"):
    return [unescape(p) for p in re.split(r"(?<!\\)" + re.escape(sep), v)]

def cards(text):
    text = re.sub(r"\r?\n[ \t]", "", text)  # unfold folded lines
    card = None
    for line in text.splitlines():
        if line.upper() == "BEGIN:VCARD":
            card = []
        elif line.upper() == "END:VCARD" and card is not None:
            yield card
            card = None
        elif card is not None and ":" in line:
            key, val = line.split(":", 1)
            card.append((key, val))

def convert(card):
    name, org, addrs = "", "", []
    for key, val in card:
        prop = key.split(";")[0].split(".")[-1].upper()  # strip "item1." group prefix
        if prop == "FN":
            name = unescape(val).strip()
        elif prop == "ORG":
            org = split_unescaped(val)[0].strip()
        elif prop == "ADR":
            addrs.append((key.upper(), split_unescaped(val)))
    if not addrs:
        return None
    # Prefer a home address
    key, parts = next((a for a in addrs if "HOME" in a[0]), addrs[0])
    parts += [""] * (7 - len(parts))
    _pobox, extended, street, city, state, zipc, country = [p.strip() for p in parts[:7]]
    lines = [l.strip() for l in street.split("\n") if l.strip()]
    a1 = lines[0] if lines else ""
    a2 = ", ".join(lines[1:] + ([extended] if extended else []))
    if not (a1 and (city or zipc)):
        return None
    return [name or org, a1, a2, city, state, zipc, country, "", "Y"]

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()

def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = Path(sys.argv[1]).expanduser()
    rows = [r for c in cards(src.read_text(encoding="utf-8", errors="replace")) if (r := convert(c))]
    if len(sys.argv) == 3:
        # Keep only the named people: names.txt, one name per line (matches full or partial name)
        wanted = [l.strip() for l in Path(sys.argv[2]).expanduser().read_text().splitlines() if l.strip()]
        kept, missing = [], []
        for w in wanted:
            hits = [r for r in rows if norm(w) in norm(r[0])]
            if not hits:
                missing.append(w)
            elif len(hits) > 1:
                print(f"  '{w}' matched several contacts: {', '.join(r[0] for r in hits)} (kept all; trim in the sheet)")
            kept += [r for r in hits if r not in kept]
        rows = kept
        if missing:
            print("  Not found (no contact, or contact has no postal address): " + "; ".join(missing))
    rows.sort(key=lambda r: r[0].lower())
    out = Path(__file__).with_name("contacts.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(rows)
    print(f"{len(rows)} contacts with addresses -> {out}")

if __name__ == "__main__":
    main()
