# Flow prompt templates

One file per image. Replace `{…}` placeholders. Attach refs in the order listed — the prompt says "first image", "second image".

Placeholders:
- `{PRODUCT}` e.g. XSculpt Huggie Earrings · `{PRODUCT_CAPS}` XSCULPT HUGGIE EARRINGS
- `{SHAPE}` one line from looking at Shopify, e.g. "thick chunky tapered crescent huggie hoop, wide and domed at the front-bottom, tapering thinner toward the hinge at the top, hinged snap closure"
- `{NOT_SHAPE}` the common wrong version, e.g. "NOT thin even round hoops"
- `{EMBLEM}` from `data/products.csv` → `emblem_position`
- `{METAL}` block from `references/metals.md`
- `{SIZE}` e.g. 15mm × 5.5mm
