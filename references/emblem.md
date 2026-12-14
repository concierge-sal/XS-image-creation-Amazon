# The SS emblem

- Artwork: the real SS monogram (interlocking geometric S S). In Flow it's the asset **`SS-MONOGRAM`** — attach it whenever the mark is visible. Never let the model draw it freehand.
- Where it sits is product-specific and comes from Shopify, not from the gold AI image. See `data/products.csv` → `emblem_position`.

| Family / type | Position (from Shopify) | Count |
|---|---|---|
| XSavage hinged hoops | Inside the hoop, hinge side | 1 per piece |
| XSculpt tapered huggies | Inside, just below the hinge at the top | **1** per piece (AI often adds a second by the closure — reject) |
| XSolid C-huggies (post + butterfly) | Front face of the butterfly back only — never inside the hoop | 1 per piece |
| Ear cuffs, rings, XStyle, XSolid Grande | Confirm on Shopify before generating | — |

On images where the mark faces away (some IMG-07 plinth shots) it may be hidden — that's fine; it must never appear in the wrong place.
