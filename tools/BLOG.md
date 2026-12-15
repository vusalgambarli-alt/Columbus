# Recent Repairs blog — how a post is made

Every post is ONE file: `blog/posts/YYYY-MM-DD-<slug>.json` (date = repair date). Push it to `main`; the deploy
workflow downloads the photos from the CRM, strips EXIF/GPS, builds the page, the `/blog/` hub, the 3 newest cards on
the home page and the sitemap, and commits the result back. Nothing else needs to be edited by hand.

## Rules (owner decisions — do not break)
- Only **real** completed jobs from the CRM (Columbus branch). Never invent a cause, part, model, age or result that
  the technician did not record. General explanation of how a part works is fine.
- **Privacy**: no customer name, no street address, no phone/e-mail, no order code, no price. City + ZIP only.
  Serial numbers must be blurred (`blur` boxes). No faces, people, family photos, mail, documents, house numbers in
  any photo — if a photo shows any of that, don't use it.
- No logos on job photos (the tech's business card in the photo is the branding).
- English text on the site. Plain, helpful, specific; no hype, no mass-produced filler.

## JSON format
```json
{
 "slug": "ge-dishwasher-no-water-dublin",          // url: /blog/<slug>/  (lowercase, hyphens)
 "ref": "<sha256 of the order code>",             // to avoid writing the same job twice; never the code itself
 "title": "GE Dishwasher Counts Down but Won't Fill (Dublin, OH)",          // H1
 "seo_title": "GE Dishwasher Not Filling With Water | Dublin, OH",           // <title>, ~60 chars
 "short": "GE dishwasher not filling",            // breadcrumb
 "desc": "One-to-two sentence meta description (~155 chars).",
 "repair_date": "2026-12-01", "published": "2026-12-04",
 "city": "Dublin", "zip": "43017",
 "appliance": "Dishwasher",                       // Refrigerator | Washer | Dryer | Dishwasher | Oven / Range | Microwave
 "brand": "GE", "model": "",                      // model only if recorded in the CRM / readable on the label photo
 "product_name": "GE built-in dishwasher",         // for Article schema "about"
 "card_title": "Short card headline", "card_text": "One sentence for the card.",
 "photos": [
  {"file": "ge-dishwasher-dublin.webp", "crm_attachment": "<attachment uuid>", "cover": true,
   "alt": "Descriptive alt text", "caption": "Caption under the photo.", "card_alt": "Alt for the card thumbnail"},
  {"file": "ge-dishwasher-model-label.webp", "crm_attachment": "<uuid>", "blur": [[0.05, 0.55, 0.95, 0.75]],
   "alt": "...", "caption": "Model label. Serial number blurred."}
 ],
 "sections": [
  {"h": "The problem", "html": "<p>...</p>{photo:0}"},
  {"h": "The model", "html": "<p>...</p>{photo:1}"}
 ],
 "related": [["Dishwasher not draining", "/guides/dishwasher-not-draining/"]]
}
```
- `{photo:N}` places photo N (0-based) inside a section. `{PHONE}` / `{TEL}` are replaced with the business phone.
- `blur`: boxes as fractions of the photo's width/height `[x0, y0, x1, y1]` (after the photo is turned upright).
  Make them generous — cover the whole serial-number line plus margin. If unsure where the serial is, skip that photo.
- The page adds the repair-date line, a closing call-to-action with links to the city page (if `/areas/<city>-oh/`
  exists), the service page and the brand page (if it exists), and the related-guides links.

## Section order
The problem → The model (if known) → What our technician found → The fix (or "What it needs", if only diagnosed) →
Signs of this problem → Is it worth repairing? → What you can check first. 500–900 words.
Existing guides (link when relevant): see `/guides/` (Samsung 4C/5C, LG OE/IE/dE, Whirlpool F9 E1, Bosch E24/E25/E15,
refrigerator not cooling, dryer not heating, washer not draining, dishwasher not draining).

## Location rules (checked by gen3.py)
- `city` must be written exactly like a `name` in CITIES in tools/gen.py (e.g. "Grove City"); every post then links
  to that city page and to the appliance page under "Related guides" (also when the post has its own call-to-action).
- Place names: "<City>, OH" in titles, "<City>, Ohio" in sentences. A post that names another state or another site's
  city (WRONG_PLACES in gen3.py) is skipped by the build ("skip (wrong place name ...)") — fix the JSON and push again.
- City unknown: leave `city` and `zip` empty (the page says "Greater Columbus"). Never invent a city.
