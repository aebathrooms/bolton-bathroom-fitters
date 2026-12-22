# Bolton Bathroom Fitters

Independent review build for Adrian's bathroom fitting work. The public domain and existing AE website have not been changed.

## Review

Run these commands from the extracted kit root in a terminal with Python 3.12 or newer and Node.js 20 or newer. No packages need installing.

```sh
python src/build.py
python check.py
node --check src/site.js
node test-form.mjs
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8080/ in a browser. Stop the review server with Ctrl+C. The Python server serves the front end only. Local and preview hosts use a demonstration submission. Calls, email, Google and WhatsApp links point to real destinations.

For an optional standalone review copy, run `python portable.py` from the kit root after building. Open `Bolton-Bathroom-Fitters-Preview.html` in a browser. It embeds all 20 visitor pages and media. Keep that file out of the public output. Use the actual build for search, performance and accessibility testing.

## What to edit

- `editorial/services.json` contains six service pages. Keep service names aligned with the API allowlist.
- `editorial/rooms.json`, `editorial/stories.json` and `editorial/sizes.json` describe the project photos, five case studies and asset dimensions. Keep photo ordering aligned with the before and after controls and planner.
- `src/core.py` holds the business details, header, footer, photo components and structured data. `src/build.py` holds the page copy and builds every page.
- `src/site.js` runs the comparison, room finder, gallery filters, photo viewer and enquiry form. Rooms are referenced by their stable `id` in `rooms.json`, so adding a job never breaks an old link.
- `src/site.css` holds all styling. Colours and fonts are the variables at the top. Red is reserved for enquiry buttons.
- `tools/make_images.py` (needs Pillow) recreates the phone-sized photo copies after adding photos. The normal build does not need it.
- **Keep dist/media and dist/icon.svg in version control.** These are supplied source assets as well as deployment assets. The generator does not download the originals. Do not clear the whole dist folder. Remove obsolete page directories explicitly when changing routes.
- `functions/api/enquiry.js` is the Cloudflare Pages Function. `test-form.mjs` uses simulated requests and mocked upstream responses. No email delivery is exercised.
- `check.py` checks internal links, metadata, structured data, sitemap coverage and project files. It does not evaluate browser layout or search rankings.

## Settings

In `src/core.py`: `FORM_KEY` (Web3Forms key for this site), `GTM` (loads only after cookie consent), `INSURED_UNTIL` (the insurance line disappears by itself on that date) and `UPDATED`.

If `FORM_KEY` is empty the form posts to `/api/enquiry`, which only exists on Cloudflare Pages. On any other host, set `FORM_KEY` before going live or the form cannot deliver.

## Publishing

The public site is the `dist` folder only. Never publish the repository root.

- **Current Apache hosting:** put the contents of `dist`, including the hidden `.htaccess`, in the web root after backing up WordPress. DNS and email stay as they are.
- **Cloudflare Pages:** build command `python src/build.py && python check.py`, output `dist`. Set `WEB3FORMS_ACCESS_KEY` as a secret. The domain must move to Cloudflare DNS, so copy the mail records first.

After switching: send one approved test enquiry, check the old ad links, then submit the sitemap in Search Console.

The main AE website lives in a separate repository and is not part of this project.
