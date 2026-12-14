# Source of truth

When two sources disagree, the higher one wins. Fix the lower one.

| # | Question | Source of truth | Where |
|---|---|---|---|
| 1 | Is this allowed on Amazon? | Amazon policy | `docs/sop/06-amazon-image-policy.md` |
| 2 | What does the product look like (shape, thickness, taper, closure, emblem position)? | **Live Shopify images** in the collection "AMAZON/TIK TOK - Initial X.S Capsule Release" (handle `xs-collection`), the packshot of the **same metal** | `data/shopify-references.csv` (re-pull with `tools/build_shopify_refs.py`) |
| 3 | What does the metal look like? | **Shopify image of that metal.** Silver = bright cool-white polished rhodium, never grey, never blue, no warm tint | `references/metals.md` |
| 4 | How does it sit on the ear / hand, at what size? | **That product's actual Shopify model shot** (same metal if it exists) | `data/shopify-references.csv` kind = `model` |
| 5 | Which person may appear? | X.S models only; for a metal variant, **the same model as the approved gold set** | `references/models.md` |
| 6 | Barcode, style code, size name | Shopify variant barcode; style code from the Drive product folder | `data/products.csv` |
| 7 | Layout, headline, crop, background of each image | The **approved FINAL - Gold set** of that product | Drive `FINAL - Gold` |
| 8 | Fonts, colours, packaging | Brand rules | `references/brand-style.md` |
| 9 | Words on the image | 7-image spec + metal copy table | `docs/image-set/7-image-spec.md` |
| 10 | The SS emblem artwork | Real SS monogram file (Flow asset `SS-MONOGRAM`) — never AI-drawn | `references/emblem.md` |

Never a source of truth: AI output, file names on Shopify (several name the wrong product — see warnings in `data/shopify-references.csv`), memory of an earlier set, or another product's images.
