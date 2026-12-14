# SOP 03 — Google Flow playbook

- Project: https://flow.google.com/project/7aee94f2-5df4-4db1-beec-e53782c08ae1 · model **Nano Banana 2.1** · 1:1.
- Shared reference assets already in the project: see `references/flow-assets.md`.

## Upload reference files
1. Name files before upload so the picker search finds them (`XSOE-gold-IMG-03.jpg`, `SHOPIFY-XSGH-PACKSHOT.png`).
2. "+" (Add media) top right → **Upload**. Max ~3.8 MB per batch through the browser tool; send 3–4 files at a time.
3. Automation tip (Claude in Chrome): the native file dialog can't be driven, so before clicking Upload run this in the page, then target the hidden input `#xsfile`:
   ```js
   const o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){this.id='xsfile';document.body.appendChild(this);return}return o.call(this)};document.querySelectorAll('*').forEach(e=>{if(e.scrollTop>0)e.scrollTop=0});
   ```

## Getting a clean Shopify reference
Open the CDN URL with `&width=760` (or 900), pin the image full-height (`position:fixed;height:100vh`), screenshot/crop, save as `SHOPIFY-<CODE>-<MODEL|PACKSHOT>-<METAL>.png`. Crop tight to the product for packshots so the shape fills the frame.

## Building a generation
1. Prompt bar "+" opens the reference picker → type the asset name → **Add to prompt**. Repeat per ref, in the order the prompt names them ("first image", "second image"…).
2. Paste the prompt from `prompts/`, fill the placeholders, submit.
3. Clicking a tile opens the viewer/editor; if the URL gains `/edit/…`, go back to the project URL.
4. Layout coordinates move when the window size changes — take a screenshot before clicking.

## Previewing
Zoom the page out (`document.body.style.zoom='0.3'`) to see the newest tiles at once; reset to `1` afterwards. Previews are small — final judgement is on the 2K download only.

## Downloading
Flow can't send to Drive. Sally downloads each approved tile at **2K** and attaches it in chat; Claude then runs the QA gate and uploads.
