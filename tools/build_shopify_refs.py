#!/usr/bin/env python3
"""Turn the live Shopify snapshot (data/shopify/xs-collection_*.tsv) into
data/shopify-references.csv: one row per image, classified as
true-to-scale / packshot / model, with a warning when the file name names
another product or metal. Re-run after every new Shopify pull.

Usage: python3 tools/build_shopify_refs.py [snapshot.tsv]
"""
import csv, glob, re, sys, pathlib

CDN = "https://cdn.shopify.com/s/files/1/0836/8458/9859/files/"
root = pathlib.Path(__file__).resolve().parents[1]
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob(str(root / "data/shopify/xs-collection_*.tsv")))[-1]

def kind(name):
    n = name.lower()
    if "true-to-scale" in n:
        return "true-to-scale"
    # studio model / lifestyle shots use the "SALLYSKOUFIS_-", "SALLY-SKOUFIS_-", "SALLYSKOUFIS_X" or "SALLYSKOUFISX." patterns
    if re.match(r"(sallyskoufis_|sally-skoufis_|sallyskoufisx\.|sally-skoufis-x\.)", n):
        return "model"
    return "packshot"

def metal_of(text):
    t = text.lower()
    if "black" in t or "blk" in t: return "black"
    if "gold" in t: return "gold"
    if "silver" in t: return "silver"
    return ""

FAMILY = re.compile(r"x\.?\s?(savage|sculpt|solid|style|sense|shift)", re.I)

rows = []
for line in open(src, encoding="utf-8"):
    if line.startswith("#") or not line.strip():
        continue
    handle, product, variants, images = line.rstrip("\n").split("\t")
    metal = metal_of(handle)
    fam = product.split()[0].lower()  # e.g. xsculpt
    for i, img in enumerate(images.split(), 1):
        name = img.split("?")[0]
        warn = []
        m = FAMILY.search(name)
        if m and ("x" + m.group(1).lower()) != fam:
            warn.append(f"file name says X{m.group(1).title()}: check it shows {product}")
        im = metal_of(name)
        if im and metal and im != metal and not (metal == "silver" and "sterling" in name.lower()):
            warn.append(f"file name says {im}: check the metal")
        if "vermeil" in name.lower():
            warn.append("file name says Vermeil (product is plated brass)")
        if "grande" in name.lower() and "grande" not in product.lower():
            warn.append("file name says Grande: check the size")
        if "petite" in name.lower() and "petite" not in product.lower():
            warn.append("file name says Petite: check the size")
        rows.append({
            "handle": handle, "product": product, "metal": metal,
            "barcodes": variants, "position": i, "kind": kind(name),
            "url": CDN + img, "warning": "; ".join(warn),
        })

out = root / "data/shopify-references.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print(f"{len(rows)} images from {src} -> {out}")
print(sum(1 for r in rows if r['warning']), "with warnings")
