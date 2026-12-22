# QA report, 22 December 2026

Local build only. Nothing is live, and no enquiry, email or WhatsApp message was sent.

## Tested in Chrome
- All 21 pages at 320, 375, 430, 720, 768, 844 (landscape), 1024, 1440 and 1920px: no sideways scrolling, no page errors, no third-party requests. The 720px pass also stands in for 200% zoom on a 1440px screen.
- Buttons, selects and accordions at 375px are at least 43px in both directions.
- Menu, Escape and focus return; comparison; photo viewer with arrow keys; filters, empty state and reset.
- A chosen room, service or room-finder answer reaches the form. A plain visit starts with an empty form.
- Old ad links `/#quick`, `/#quality`, `/#best`, `/#freeQ` and `/#quote` land on the right section with a query string present.
- Gallery photos and text are present with JavaScript off.

## Simulated
- Live-host form in the browser with a fake server: success, rejection, malformed reply and network failure. A double submit posted once. The lead event fired once, and only on success.
- 15 endpoint tests with fake requests, including missing key, wrong origin, spam trap and timeout.
- Phone speed on a throttled local connection (4x slower CPU, about 1.6 Mbps): largest paint 1.3 to 1.8s, layout shift 0. These are lab figures, not visitor data.

## Not tested
- Safari, Firefox, real phones or a screen reader.
- Real form delivery, a real 404 response from the host, request limits, Rich Results Test, analytics and consent.

## Audit changes
- **Enquiries:** three next steps beside the form, no consent tick box, customer words in the first screen, answers on payment, insurance and supply.
- **Google:** new page for customers who bought their own suite, image sitemap, wider service areas, richer structured data.
- **AI search:** comparison tables, job durations counted from the 14 real jobs, `llms.txt`, a dated and named source.
- **Tracking:** the domain's existing Tag Manager container loads only after consent. A successful form fires the event the existing Google Ads form conversion listens for. Real conversions have not been tested.

## Search map
| Page | Main search it answers |
| --- | --- |
| / | bathroom fitters Bolton |
| /services/ | which kind of job is mine |
| /bathroom-refits/ | bathroom renovation and installation Bolton |
| /walk-in-showers/ | bath to shower conversion Bolton |
| /small-bathrooms/ | small bathroom and cloakroom fitters |
| /en-suites/ | en-suite fitters |
| /wet-rooms/ | wet room installers Bolton |
| /bathroom-panels/ | bathroom wall panel fitters |
| /fitting-your-own-suite/ | fitter for a bathroom I have bought |
| /projects/ and five job pages | local before and after examples |
| /about/, /faqs/, /contact/ | who comes, practical questions, booking |
| /quote/ | paid traffic only, noindex |

## Before launch
1. A Web3Forms key for this site, then one approved test enquiry seen in the inbox.
2. A backup of the current WordPress site.
3. Adrian confirms the copy, photo and review permissions, guarantee, insurance, payment terms and privacy wording. Reviews by Anne Hampson, James Marsland and Bunnies NorthWest come from the current landing page and need matching to Google.
4. A test conversion in Google Ads after launch.
5. Search Console access for this domain.
