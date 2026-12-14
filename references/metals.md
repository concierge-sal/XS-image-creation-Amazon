# Metal References

## X.S capsule — production metal blocks (Google Flow, Dec 2026)
The **Shopify image of the same product and metal is the colour target** — attach it to every prompt. Words alone drift.

| Metal | Paste as `{METAL}` | Never |
|---|---|---|
| 18K Gold Plated | `warm 18k yellow gold plated finish, rich polish, matching the gold Shopify image` | orange, brassy |
| Premium Silver Rhodium Plated | `bright cool-white polished silver rhodium, pure neutral white-silver mirror polish, exactly matching the silver Shopify image` | grey, blue, warm/gold tint, gold glow from the scene |
| Premium Black Rhodium Plated | `deep black rhodium plating, glossy gunmetal-black with subtle dark reflections, exactly matching the black Shopify image` | matte plastic, brown |

Silver was checked side by side with Shopify on 11–14 Dec 2026: earlier "sterling" wording rendered too grey; the block above is the approved tone. Flow asset `SHOPIFY-SILVER-REF` is the shared silver colour swatch.

Listing/image finish names: "18K Gold Plated", "Premium Silver Rhodium Plated", "Premium Black Rhodium Plated" (plated always kept). On images: `PREMIUM SILVER RHODIUM PLATED` / `PREMIUM BLACK RHODIUM PLATED` (decided 14 Dec 2026).

---
## Original reference table (all collections)

Names below are the metal names used on sallyskoufis.com. Use the **exact name** that is on the SKU's Amazon listing, and paste its prompt block into `{METAL_BLOCK}`.

## Visual reference files (Google Drive — open and attach as image reference)
| Reference | Drive link |
|-----------|-----------|
| Black Metal Reference | https://drive.google.com/file/d/1swtl9ouI4WgWdywq78SE5ShA1EAWgEH6/view |
| Color, Size and Position Reference | https://drive.google.com/file/d/1-EjuL-1OMhZXkd8uIAElvBIUblElJ5VG/view |
| Gold Sample | https://drive.google.com/file/d/17jRJwmLlR7GiKFpAPvhfAoCKlsvh8B25/view |
| Shadow, White Gems, Size and Position Reference | https://drive.google.com/file/d/1cq5ywwMr3g8dMp3ot5dB6IgKFg8OXZmB/view |
| Shadow.psd (shadow template) | https://drive.google.com/file/d/1cDFwHdbxUvK_xrvjAio0N7XMNfAftE12/view |
| Silver (stone-in-metal) | https://drive.google.com/file/d/15AuneXZe645dzkZJpPQEAT13MhMWT1nZ/view |
| Metal reference folder | https://drive.google.com/drive/folders/14Xb7QYkd_k8bmgzBeFYjm-IZaF5pqJQW |
| Gem/shadow reference folder | https://drive.google.com/drive/folders/1t7fppsxRaXfPWa30o7IYMOSUcqT0rZ3H |

## Metal blocks
| Metal (website name) | Website swatch | Prompt block |
|---|---|---|
| 18K Gold / 18K Yellow Gold | `#D4AF37` | `warm 18k yellow gold, rich polished finish, soft warm highlights, not orange, not brassy` |
| 18K Gold Vermeil | `#D4AF37` | `18k gold vermeil over sterling silver, warm yellow gold tone, high polish` |
| 18K Yellow Gold Plate / 18K Gold Plated Brass | `#D4AF37` | `18k yellow gold plated finish, warm even gold tone, high polish` |
| 18K Rose Gold | `#E3A177` | `soft pink 18k rose gold, warm polished finish` |
| 18K White Gold | — | `bright 18k white gold, cool white polish` |
| Sterling Silver (925) | `#C0C0C0` | `bright sterling silver, cool neutral silver tone, polished` |
| Premium Silver Rhodium / Silver Rhodium Plate | `#E3E3E3` | `bright white silver rhodium plating, crisp mirror reflections, neutral tone` |
| Brushed Silver / Brushed Premium Silver Rhodium | `#D9D9D9` | `brushed satin silver finish, soft linear texture, low shine` |
| Premium Black Rhodium / Black Rhodium Plate | `#1C1C1C` | `deep black rhodium plating, glossy gunmetal-black finish, subtle dark reflections` (match Black Metal Reference) |
| Platinum | `#E5E4E2` | `platinum, cool bright white-grey metal, polished` |
| Platinum Black | `#4A4A4A` | `dark platinum black finish, subtle sheen` |
| Recycled Aluminium & (Black Rhodium / Sterling Silver / 18K Gold) | — | `recycled aluminium paired with {metal}, matched finishes` |

## Rules
- Metal described in prompt, image text and Amazon listing must be identical. "Plate/Plated/Vermeil" must never be shortened to imply solid metal.
- Lighting for all metals: `soft diffused studio light, controlled highlights, no blown-out hot spots, true-to-life colour`.
- Shadow style follows `Shadow.psd` (soft contact shadow; on Main it must not create grey patches).
