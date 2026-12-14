# SOP 01 — Product workflow (one product, one metal)

Inputs: a row in `data/products.csv`. Output: 7 checked images in the product's Drive `FINAL - <Metal>` folder.

1. **Pick the product + metal.** Note style code, barcode for that metal, emblem position, TTS layout (`data/products.csv`).
2. **Pull the live Shopify references** for that handle+metal: packshot, model shot, true-to-scale (`data/shopify-references.csv`; refresh with `python3 tools/build_shopify_refs.py` after a new snapshot). Read the `warning` column — some files show a different product.
3. **Look at them.** Write down, in one line each: shape (e.g. "thick tapered crescent, wide at bottom, thin at hinge"), closure, emblem count + position, metal tone. This line goes into every prompt.
4. **Gather the gold master** (for silver/black): download the 7 `FINAL - Gold` images (`docs/sop/02-metal-variants.md`).
5. **Upload to Flow** with clear names (`docs/sop/03-google-flow.md`): `<CODE>-gold-IMG-0X`, `SHOPIFY-<CODE>-PACKSHOT-<METAL>`, `SHOPIFY-<CODE>-MODEL-<METAL>`.
6. **Generate the 7 images** with the prompt templates in `prompts/` and the refs table in `docs/image-set/7-image-spec.md`.
7. **Preview** all 7 in Flow; redo obvious misses before asking for downloads.
8. **Download at 2K** (Sally downloads from Flow and attaches them; Flow can't push to Drive).
9. **QA gate** each full-size image against Shopify (`docs/sop/04-qa-gate.md`). Fail → regenerate that image only.
10. **Deliver** to Drive (`docs/sop/05-drive-delivery.md`) and update `data/products.csv` + `data/status.md`.
11. **Amazon** upload/submission only on Sally's explicit yes (`docs/sop/07-amazon-submission.md`).
