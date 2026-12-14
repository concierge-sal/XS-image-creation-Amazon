# SOP 04 — QA gate (every image, before Drive)

Compare the **full-size 2K image** with the **Shopify image of the same product and metal**. One fail = regenerate that image. Log the result in `data/status.md`.

| # | Check | Pass when |
|---|---|---|
| 1 | Product | It is this product (not a sibling size or another family). Size reads right next to fingers/ear |
| 2 | Shape | Same profile as Shopify: taper vs even tube, thickness, open C vs closed hoop, post + butterfly vs hinge, ring dome |
| 3 | Both pieces match | In pairs/two-ear shots both earrings are the same shape |
| 4 | Emblem | Exactly the number shown on Shopify (usually one), in the Shopify position (`data/products.csv` → `emblem_position`), real SS monogram, crisp where it is meant to be legible |
| 5 | Metal | Matches Shopify tone for that metal. Silver: bright cool-white, no gold, no grey, no blue, no warm glow from the scene |
| 6 | Model | X.S model, **same woman as the gold set**, natural, earring correctly worn |
| 7 | Text | Exact copy from `docs/image-set/7-image-spec.md`, spelled right, ™ present, no overlap with product/fingers/face, same size as the rest of the set |
| 8 | Brand | Only black / white / grey / X.S red; brand fonts; packaging = black box, wax seal, black card |
| 9 | Amazon | 1:1, no badges/claims not allowed (`06-amazon-image-policy.md`) |
| 10 | File | 2K, JPG, correct name (`05-drive-delivery.md`) |

Write the result per image: `IMG-0X PASS` or `IMG-0X FAIL – <reason>`.
