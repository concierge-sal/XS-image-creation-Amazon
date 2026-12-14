# XS by SALLY SKOUFIS™ — Amazon image system

How we make the 7 Amazon listing images for every product in the X.S capsule, in every metal, so each set is right the first time: correct product, correct metal, correct emblem, correct model, on brand, and Amazon-compliant.

**This repo holds the rules, references and data. It never holds finished images.** Finished images live in Google Drive (`FINAL - Gold`, `FINAL - Silver`, `FINAL - Black` per product).

## Start here
| If you want to… | Read |
|---|---|
| Know what is true when two things disagree | [`SOURCE_OF_TRUTH.md`](SOURCE_OF_TRUTH.md) |
| Run a product end to end | [`docs/sop/01-workflow.md`](docs/sop/01-workflow.md) |
| Make the silver or black set from an approved gold set | [`docs/sop/02-metal-variants.md`](docs/sop/02-metal-variants.md) |
| Drive Google Flow (refs, uploads, prompts, 2K download) | [`docs/sop/03-google-flow.md`](docs/sop/03-google-flow.md) |
| Check an image before it goes in Drive | [`docs/sop/04-qa-gate.md`](docs/sop/04-qa-gate.md) |
| Name and upload to Drive | [`docs/sop/05-drive-delivery.md`](docs/sop/05-drive-delivery.md) |
| Know what each of the 7 images must show and say | [`docs/image-set/7-image-spec.md`](docs/image-set/7-image-spec.md) |
| Copy a Flow prompt | [`prompts/`](prompts/) |
| Find a product's barcodes, Drive folders, emblem spot, status | [`data/products.csv`](data/products.csv) |
| Find the live Shopify packshot / model shot for a product+metal | [`data/shopify-references.csv`](data/shopify-references.csv) |
| See what's done and what's open | [`data/status.md`](data/status.md), [`docs/open-questions.md`](docs/open-questions.md) |

## Layout
```
SOURCE_OF_TRUTH.md     what wins when sources disagree
CLAUDE.md              hard rules for any AI agent working this repo
docs/sop/              01 workflow · 02 metal variants · 03 Google Flow · 04 QA gate
                       05 Drive delivery · 06 Amazon policy · 07 Amazon submission · 08 source resolution
docs/image-set/        the 7-image spec (layout + exact copy per metal)
docs/open-questions.md decisions waiting on Sally
prompts/               Flow prompt templates, one per image, metal-swappable
references/            metals · brand style · models · emblem · Flow asset names · gems · X.S range
data/                  products.csv (16 capsule products) · shopify-references.csv (generated)
                       shopify/ raw live snapshots · status.md
reference-sets/        approved benchmark images, models, brand info, competitor layouts
tools/                 build_shopify_refs.py · check_image.py
archive/legacy-9-slot/ the old Main + Slots 2–9 system (superseded, kept for history)
```

## Current production setup (Dec 2026)
- **Generator:** Google Flow, model **Nano Banana 2.1**, one project: https://flow.google.com/project/7aee94f2-5df4-4db1-beec-e53782c08ae1
- **Set:** 7 images per product per metal, 1:1, downloaded from Flow at **2K**.
- **Gold:** all 16 capsule products done (`FINAL - Gold`).
- **Silver:** 10 of 16 uploaded; QA re-check in progress (see `data/status.md`).
- **Black:** not started.

Rule of priority: **Amazon policy > product accuracy (Shopify) > brand rules > approved gold layout > creativity.**
