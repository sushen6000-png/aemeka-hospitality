# AEMEKA Hospitality — website

Marketing site for AEMEKA Hospitality, a healthcare management company that arranges
treatment at accredited Indian hospitals and the travel, stay and aftercare around it,
under commission and service agreements with hospitals, hotels and travel companies.

Static HTML, one stylesheet, one small JavaScript file. No framework, no build step,
no dependencies. Deployable to GitHub Pages, Netlify, Cloudflare Pages or any host.

---

## Quick start

```bash
python3 build.py            # writes the site into ./site
python3 build.py --out .    # writes the pages next to build.py (this repo layout)
```

Open `index.html`, or serve the folder:

```bash
python3 -m http.server 8000
```

## What is in here

| Path | What it is |
| --- | --- |
| `site_data.py` | **All content.** Brand, contact details, treatments, prices, destinations, hospitals, FAQ, sources, company model, services, partner tracks, platform scope. |
| `layout.py` | Page shell: header, footer, shared components, tables, FAQ builder. |
| `pages_main.py` | Home, treatment index, treatment detail template. |
| `pages_plan.py` | Destinations, costs, hospitals, process, visa, wellness. |
| `pages_company.py` | Partners and platform. |
| `pages_sections.py` | The eleven section pages (services, records, corporate, agents, blog). |
| `pages_info.py` | About, FAQ, contact, privacy, terms, medical disclaimer, 404. |
| `build.py` | Renders every page plus `sitemap.xml` and `robots.txt`. |
| `style.css` | The design system. Colours and type at the top as CSS variables. |
| `main.js` | Mobile nav, treatment filter, enquiry form (composes a `mailto:`). |
| `*.html` | Generated. Do not edit by hand; edit the Python and rebuild. |

50 pages: home, 22 treatment pages, treatments index, destinations, costs, hospitals,
the journey, visa, wellness, partners, platform, about, FAQ, contact, three legal pages,
a 404, and the eleven section pages — medical travel, accommodation, second opinion,
online consultation, medical records, airport pickup, insurance, patient support,
corporate healthcare, become an agent and the health blog.

## The commercial model, as the site tells it

- Asset-light: no hospitals, hotels or aircraft owned. Revenue is a fixed service or
  marketing fee from hospitals, and commission from hotels and travel partners. No
  per-patient payment from a hospital or doctor (NMC conduct rules, 6 October 2026).
- The patient pays the hospital directly, at the hospital's own price. No mark-up.
- Four partner tracks: hospitals and clinics; hotels and serviced apartments; travel
  companies and airlines; agents, insurers and employers.
- The site says all of this on the page, because patients ask and partners should know
  what they are buying.

## The case desk (backend)

`backend/` is the case management service: a patient enquiry is saved to a
Postgres database as a case, staff work it in an admin panel, and partner
hospitals and source-market agents get their own portals. Node.js, Postgres,
no framework build step. Its own README explains how to run it and what it needs.

It is not deployed yet. It needs a Postgres database and a host (free tiers
exist); the static site stays on GitHub Pages either way. Until `API_BASE` in
`main.js` points at a running instance, the enquiry form composes an email as
before, so nothing is broken in the meantime.

## Before this goes live

1. **Contact details.** `SITE` in `site_data.py` holds the name, email, phone, WhatsApp
   number and domain. The email is set to the operator's address
   (`sushen6000@gmail.com`) as an interim; the phone, WhatsApp and domain are still
   unset or placeholders. Fill in a phone only once a business number is approved: the
   footer and the contact page leave the line out while `phone_display` is empty.
2. **Canonical domain.** `SITE["base_url"]` feeds the canonical tags, `og:url`,
   `sitemap.xml` and `robots.txt`; it is the GitHub Pages address. `SITE["domain"]` is
   only the footer identity line and is empty because no domain is owned yet: do not
   put `aemeka.com` there, it belongs to someone else and is parked for sale.
3. **Enquiry form.** It composes an email in the visitor's own mail app until the case
   desk is deployed. Set `API_BASE` in `main.js` to the backend origin and it saves the
   enquiry to the database instead, with the reports attached.
4. **Photography.** The site uses typography, colour and inline SVG only. Add real
   photographs of hospitals, partner hotels, cities and the team.
5. **Legal review.** `privacy.html`, `terms.html` and `disclaimer.html` were drafted here
   and have not been reviewed by a lawyer. The pages no longer carry a draft notice, so
   get them reviewed before commercial launch. Keep that note in the repo, not on the site.
6. **Claims.** Every price, visa rule and accreditation count carries its source on the
   page. Change a number, change the source too.

## Publishing on GitHub Pages

1. Push the repo to GitHub.
2. Settings → Pages → Source: *Deploy from a branch* → Branch: `main`, folder `/ (root)`.
3. The site appears at `https://<username>.github.io/<repo>/`.
4. Add a custom domain when you have one, and set `SITE["domain"]` to match.

`.nojekyll` is included so GitHub Pages serves the files as they are.

## Sources behind the content

- **Ministry of Tourism / PIB**, *Promotion of Medical Value Travel*, 21 December 2026 —
  medical visa arrivals (Bureau of Immigration figures reported to Parliament) by country
  and visa type 2023–2025, the November 2026 visa overhaul, the Heal in India portal.
  The arrivals series fell from 6,59,356 in 2023 to 5,07,244 in 2025; it is an arrivals
  count, not a count of patients treated, and the site must not present it as growth.
- **PIB**, *Medical and Wellness Tourism in India*, 2 May 2026 — NABH hospital count.
- **ThePrint**, 26 December 2026 — the sector's known weaknesses.
- **ETHealthworld** — market size ($8.7 bn in 2025, projected $16.2 bn by 2030).
- **India Care Bridge** (2026) — indicative treatment price ranges.
- **NABH** and **Joint Commission International** directories — accreditation checks.

Price ranges are indicative package prices, not quotes, and are labelled that way
wherever they appear.

## Copy rules for these pages

Health advertising in India is governed by the NMC's professional conduct regulations, which
prohibit self-promotion, comparative claims, guarantees of outcomes and the solicitation of
patients. Every page here stays inside that line: no superlatives, no "best", no promised
results. Where a commercial term is not yet decided (book versus introduce, free versus paid,
commission rate, introducer versus broker) the page describes the process and says the term is
confirmed in writing before the patient commits. Do not replace those lines with invented terms.

## Known gaps

See `ROADMAP.md`: what is built, what the 18-section platform needs, and what is
deliberately not built yet.
