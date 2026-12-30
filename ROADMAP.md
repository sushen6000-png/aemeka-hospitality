# Roadmap — AEMEKA Hospitality

Built 29 December 2026, rebranded the same day. This is the marketing site and the
front door of the platform that follows it.

## What is built

**All 18 sections have their own live page** (29 December 2026): home, treatments, hospitals,
medical travel, accommodation, second opinion, online consultation, medical records, airport
pickup, insurance, patient support, corporate healthcare, partners, become an agent, about,
health blog, contact — plus costs, destinations, visa, the journey, wellness, platform, FAQ and
the legal pages. 50 pages in total.

- **39 pages.** Home, 22 treatment pages, treatments index, destinations, costs,
  hospitals, the patient journey, visa, wellness, **partners** (four tracks, agreement
  process, partner standards), **platform** (scope and build order), about, FAQ,
  contact, privacy, terms, medical disclaimer, 404.
- **Model-first structure.** The home page and the partners page explain the commission
  and service-agreement model in the company's own words: asset-light, no mark-up on a
  hospital bill, patients pay the hospital, partners pay us.
- **Data-driven.** Content lives in `site_data.py`. A new treatment, city or partner
  track is one entry plus a rebuild.
- **Design system.** Premium corporate palette (navy, ivory, brass), one stylesheet,
  responsive to 360 px, reduced-motion support, accessible nav and accordions.
- **SEO basics.** Unique titles and descriptions, canonicals, Open Graph, `Organization`
  and `FAQPage` structured data, sitemap, robots.
- **Trust layer.** Sourced statistics, a "standards we hold partners to" section, and a
  hospital page that teaches verification rather than asking for trust.

## What the 18-section platform changes

The marketing site is the right thing to have now: it can be published this week and it
defines the company's public voice. The platform is a different kind of build, and the
sooner that is said, the cheaper it is.

**Three things the platform needs that a static site cannot give:**

1. **Identity and roles.** Patients, hospital staff, hotel staff, travel partners,
   agents, and AEMEKA staff. Each sees a different slice of the same case. That means
   authentication, invitations, permissions and an audit log — the hardest part of the
   whole system, and the part that decides whether hospitals trust it.
2. **A database with one case record.** A case is the unit: patient, treatment,
   hospital, estimate, visa, flight, hotel, discharge, follow-up, settlement. Everything
   else in the platform is a view onto that record. Get this schema wrong and every
   portal is rebuilt later.
3. **Documents and money.** Medical records are the most sensitive data a company can
   hold; settlement statements are the most disputed. Both need storage, versioning,
   access rules and retention from day one.

**Recommended shape when he sends the 18 sections:**

| Layer | Choice | Why |
| --- | --- | --- |
| Front end (public site) | This static build, or Next.js once sections need dynamic content | Zero hosting cost now, no lock-in |
| App (portals) | Next.js (App Router) + TypeScript | Server-side auth, one codebase for four portals, good SEO on public pages |
| Database | PostgreSQL (Supabase or managed RDS) | Relational case model, row-level security per role |
| Auth | Supabase Auth or Auth0, with MFA for staff | Invitations, roles, sessions handled properly |
| Files | S3 or equivalent, private buckets, signed URLs | Medical reports never on a public URL |
| Payments | Hospital-direct, with an invoice and settlement ledger only | Do not hold patient treatment money |
| Hosting | Vercel or Cloudflare | Preview deploys per branch |
| Compliance | Consent records, retention policy, DPDP Act (India) and GDPR where EU patients are involved | Health data, cross-border |

**Sequence that de-risks it:** data model → patient portal (upload, estimate, discharge
papers) → admin panel (pipeline, verification, settlement) → partner portal → agent
portal → integrations. Build the admin panel before the partner portal, even though
partners shout louder: without internal case control, a partner portal exposes chaos.

**What to hold back:** no patient data in any portal until the consent, retention and
access design is reviewed. A demo with fake data is fine and worth building early.

## Next, in the order that pays

### Phase 1 — make it real (needs the owner)

- [ ] Logo files (SVG + PNG), brand guidelines, palette confirmation.
- [ ] Real email, phone and WhatsApp; domain; business address.
- [ ] Photography: hospitals, partner hotels, cities, team.
- [ ] Signed partner agreements before any partner is named on the site.
- [ ] Legal review of the three legal pages, plus the commission disclosure wording.

### Phase 2 — enquiries

- [x] Case desk backend: enquiries saved to Postgres with the enquiry type, consent
      version and retention date. Built 30 December 2026 in `backend/`. Not deployed yet:
      it needs a database and a host.
- [x] Secure file upload for medical reports (private storage, authenticated download,
      type and size limits, retention date per case).
- [x] Admin panel and partner and agent portals, scoped by role and audited.
- [ ] Deploy the backend, point `API_BASE` in `main.js` at it, and send the first
      real enquiry through it.
- [ ] WhatsApp Business click-to-chat and a saved-reply flow.
- [ ] Privacy-friendly analytics and Search Console.

### Phase 3 — the pages that win search

- [ ] Country landing pages: Bangladesh, Iraq, Uzbekistan, Somalia, Kenya, Nigeria,
      Oman (the 2025 arrival data says where the demand is).
- [ ] City pages with hospital, hotel and airport detail.
- [ ] Doctor and hospital profiles, with consent and a verification date.
- [ ] Guides: visa rejections, travelling with an attendant, aftercare at home, how to
      spot a fake facilitator.
- [ ] Video walkthrough of what happens on arrival.

### Phase 4 — languages

Arabic (Iraq, Oman, Saudi), Bengali (two-thirds of arrivals), French (West Africa),
Russian (Uzbekistan, Kazakhstan), Swahili (Kenya, Tanzania). `hreflang` plus a switcher;
no machine translation on medical pages without a native reader.

### Phase 5 — the 18-section platform

Per the section list when it arrives. The build order above is the recommendation.

## Deliberately not built yet

- **Testimonials.** They convert and they must be real; collect with written consent.
- **Online payment of treatment costs.** Money goes to the hospital.
- **Outcome statistics.** No hospital's numbers until a hospital gives them in writing
  and agrees to be named.
- **A booking engine.** Medical travel is a conversation before it is a transaction.
