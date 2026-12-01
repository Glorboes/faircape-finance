# Fair Cape Finance

A responsive, multi-page website for Fair Cape Finance in Pinelands, Cape Town.

## Preview

https://faircape-finance.wxzpdsh88y.chatgpt.site/ (private Sites preview)

## Run locally

No build step or dependencies are required. From this directory:

```sh
python3 -m http.server 4173 --directory dist
```

Open http://localhost:4173.

## Structure

- `dist/index.html`: homepage with a short "set sail" opening intro (plays once per visit, skippable, off for reduced-motion visitors)
- `dist/services.html`: investment advice, tax planning, wills & estates, retirement planning
- `dist/about.html`: about the business
- `dist/learn.html`: learning centre and compound-growth calculator
- `dist/documents.html`: printable preparation checklists
- `dist/contact.html`: contact placeholders and Howard Centre map
- `dist/style.css` and `dist/app.js`: shared styling and interactions
- `dist/assets/`: supplied company logo
- `.openai/hosting.json`: existing Sites deployment configuration
- `MEDIA-CREDITS.md`: media sources and design reference

## Design: "Open Water"

The logo's own colours: navy `#0f2c4a` / `#0d253f`, gold `#f2cb70` and silver `#a3a7ab`–`#d9dbdd` on clean white, with sailing-led wording throughout: clear water, no hidden currents, honest forecasts, ports of call, the voyage. Built for older clients:

- 19px base text (22px with "Larger text"), Atkinson Hyperlegible body type and Fraunces headings
- Reading options (larger text, high contrast, read aloud) always visible at the top of every page and remembered on the device
- Large buttons (56px+), visible navigation on every screen size (no hidden menu), sticky header
- No visible arrows or chevrons on links or buttons (per the project DESIGN.md); actions use clear labels, underlines and colour
- Gentle motion only: scroll reveals, drifting waves, words lighting up as you scroll; all switched off for reduced-motion visitors
- Checklists print in large, clear type

## Accessibility

Visible mobile navigation, readable text, keyboard focus states, a skip link, optional larger text and high contrast, and browser-supported read-aloud. Background film is muted and pausable; mobile and reduced-motion visitors choose whether to play it.

## Before public launch

Confirm company information, the four services and how fees work, licensing (FSP number) and regulatory disclosures, and the "four promises" wording (clear water, no hidden currents, honest forecasts, your hand on the tiller); provide WhatsApp and email details, office suite and visiting hours; replace draft content and supply approved company documents. Educational material is general information, not personalised advice.

## Booking form

`dist/contact.html#book` has a full booking form (name, phone, optional email, contact preference, topics, meeting type, best time, optional date and message, POPIA consent). GitHub Pages has no server, so the form needs a form service to deliver requests:

1. Create a form with a service such as Formspree (or Web3Forms) using the business email address.
2. In `dist/contact.html`, set the form's `data-endpoint` to the service URL, e.g. `data-endpoint="https://formspree.io/f/xxxxxxx"`. If the service needs a key, also add `data-access-key="..."`.

Until then the form validates answers but sends nothing, and says so clearly. Service pages link to `contact.html?topic=investments|tax|wills|retirement#book`, which pre-ticks that topic.

## Hosting

GitHub Pages publishes the `main` branch root; `index.html` at the root forwards visitors to `dist/index.html`, and `.nojekyll` serves files as-is.

Serve `dist/` as the static site root. The current preview is hosted through Sites. Pushing to GitHub does not automatically deploy changes to Sites. Video, photography, fonts and Google Maps are externally hosted and require connectivity.
