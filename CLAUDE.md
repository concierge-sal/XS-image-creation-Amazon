# Rules for AI agents working the X.S Amazon image system

Read `SOURCE_OF_TRUTH.md` first. Then follow `docs/sop/01-workflow.md`.

## Never
- Never submit or publish anything to Amazon without Sally's explicit "yes" for that submission.
- Never enter passwords, codes or payment details.
- Never change Shopify product images or listings (read-only for this work).
- Never commit generated/final images to this repo. They go to Drive only.
- Never use a person who is not an X.S model. Never invent a face.
- Never let the AI draw the SS emblem from imagination — attach `SS-MONOGRAM`.

## Always
1. **Reference the real product, same metal.** Attach the Shopify packshot of the exact product+metal for every image that shows the piece, not just the gold image.
2. **Model shots:** use the product's own Shopify model shot as the size/shape/fit reference, and keep the **same model as the approved gold set** (recolour the earring, don't swap the woman).
3. **QA gate before Drive** (`docs/sop/04-qa-gate.md`): shape, thickness/taper, emblem count and position, metal tone, text spelling, model identity — compared to Shopify. Any fail → regenerate, don't upload.
4. **Re-check after upload** when asked, and log results in `data/status.md`.
5. Text never overlaps the product, fingers or face; same font size across the set.
6. Report problems plainly with the image number; don't upload "close enough".
