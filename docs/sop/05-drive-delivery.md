# SOP 05 — Drive delivery

## Folders
Every product has a Drive folder (`<STYLECODE> - <Product name>`, under the capsule parent `1c1MA1Njfmm8KzMNmdcwYE1fjylbOmRfr`). Inside it, one folder per metal, side by side:
```
<STYLECODE> - <Product>/
  FINAL - Gold/
  FINAL - Silver/
  FINAL - Black/
```
Create the metal folder in the **same parent as `FINAL - Gold`** (look up the gold folder's parent). IDs are in `data/products.csv`.

## File names
```
<STYLECODE>-<barcode of that metal>-<Metal>-IMG-0X.jpg
SUE24C026-9363472000130-Silver-IMG-04.jpg
```
- Gold sets use the older form `<STYLECODE>-18K-Gold-IMG-0X.jpg` (leave as is).
- Rings: one set per metal, named with the **US 6** barcode of that metal (decided 14 Dec 2026 — images are the same for every size).
- Metal word: `Gold`, `Silver`, `Black`.

## Upload
- Upload JPGs unconverted (Drive "disable conversion"), mime `image/jpeg`.
- Only images that passed the QA gate. To replace a failed one, upload the new file with the same name and trash the old one (ask first — trash is a delete).
- After upload, update `drive_final_<metal>` and `<metal>_set` in `data/products.csv` and add a line to `data/status.md`.
