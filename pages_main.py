# -*- coding: utf-8 -*-
"""Home, treatment index and treatment detail pages."""
from site_data import (TREATMENTS, DESTINATIONS, FAQ, STATS, SOURCES, MODEL,
                       SERVICES, PLATFORM)
from layout import page, table, faq_block, cta_band, page_hero, icon, CAT_ICON

TOP_SLUGS = ["coronary-bypass", "knee-replacement", "cancer-surgery", "ivf",
             "bariatric-surgery", "kidney-transplant", "spinal-fusion", "dental-implants"]


def _by_slug(slug):
    for t in TREATMENTS:
        if t["slug"] == slug:
            return t
    raise KeyError(slug)


def t_card(t):
    price = ("<div class=\"price\">$%s<small>indicative package range</small></div>" % t["india"]
             if t["india"] != "on request" else
             "<div class=\"price\">Estimate on request<small>depends on workup and donor status</small></div>")
    return f"""
    <a class="card t-card" href="treatment-{t['slug']}.html">
      <div class="icon">{icon(CAT_ICON.get(t['cat'], 'sparkle'))}</div>
      <div class="cat">{t['cat']}</div>
      <h3>{t['name']}</h3>
      {price}
      <p>{t['short']}</p>
      <span class="card-link">Read more</span>
    </a>"""


# ------------------------------------------------------------------ home
def home():
    cards = "".join(t_card(_by_slug(x)) for x in TOP_SLUGS)
    dests = "".join(f"""
      <a class="dest" href="destinations.html#{d['slug']}">
        <div class="sky"></div>
        <span class="region">{d['region']}</span>
        <span class="city">{d['city']}</span>
        <p>{d['blurb']}</p>
      </a>""" for d in DESTINATIONS[:4])

    model_cards = "".join(f"""
      <div class="card">
        <span class="pill">{m[2]}</span>
        <h3 style="margin-top:.9rem">{m[0]}</h3>
        <p>{m[1]}</p>
      </div>""" for m in MODEL)

    service_cards = "".join(f"""
      <div class="card">
        <div class="icon">{icon(ic)}</div>
        <h3>{t}</h3>
        <p>{d}</p>
      </div>""" for t, ic, d in SERVICES)

    platform_cards = "".join(f"""
      <div class="card"><h3>{t}</h3><p>{d}</p></div>""" for t, d in PLATFORM[:3])

    section_links = "".join(f"""
      <a class="card" href="{href}">
        <div class="icon">{icon(ic)}</div>
        <h3>{name}</h3>
        <p>{line}</p>
        <span class="card-link">Open</span>
      </a>""" for href, name, line, ic in [
        ("accommodation.html", "Accommodation", "Stays near the hospital, priced by the week, with dates that can move.", "globe"),
        ("second-opinion.html", "Second medical opinion", "A written opinion from a specialist before you buy a ticket.", "chat"),
        ("online-consultation.html", "Online consultation", "A scheduled video call with the treating doctor, before or after.", "clock"),
        ("medical-records.html", "Medical records", "What we collect, who sees it, and how it is deleted.", "doc"),
        ("airport-transport.html", "Airport pickup", "Meet and assist, transfers, discharge transport.", "plane"),
        ("insurance.html", "Insurance", "Reimbursement, pre-authorisation and the documents a claim needs.", "wallet"),
        ("patient-support.html", "Patient support", "One named case manager from first message to follow-up.", "shield"),
        ("corporate-healthcare.html", "Corporate healthcare", "For employers, insurers and associations.", "clipboard"),
        ("become-an-agent.html", "Become an agent", "Referral agreements, verified and auditable.", "leaf"),
        ("blog.html", "Health blog", "Guides on cost, visas, hospitals and recovery.", "sparkle"),
      ])

    cost_rows = [
        ("Coronary artery bypass (CABG)", "$5,300 – 8,700", "$70,000 – 200,000", "$25,000 – 45,000", "65–97%"),
        ("Robotic total knee replacement", "$4,300 – 7,300", "$35,000 – 60,000", "$15,000 – 22,000", "51–93%"),
        ("Bone marrow transplant", "$19,700 – 35,000", "$300,000 – 800,000", "$120,000 – 220,000", "71–98%"),
        ("Robotic cancer surgery", "$6,700 – 11,000", "$40,000 – 90,000", "$20,000 – 35,000", "45–93%"),
        ("IVF with ICSI", "$3,050 – 4,700", "$15,000 – 30,000", "$7,000 – 12,000", "33–90%"),
        ("Gastric sleeve (bariatric)", "$3,900 – 6,450", "$15,000 – 30,000", "$9,000 – 15,000", "28–87%"),
    ]

    body = f"""
<section class="hero">
  <div class="wrap hero-inner">
    <div>
      <p class="eyebrow">Global healthcare management · India</p>
      <h1>Healthcare travel to India, <em>managed</em> end to end.</h1>
      <p class="lede">AEMEKA Hospitality arranges treatment at accredited Indian hospitals and everything around it: the specialist opinion, the written estimate, the visa, the flight, the hotel and the follow-up call. One agreement covers the hospital, the stay and the journey.</p>
      <div class="btn-row">
        <a class="btn btn--primary" href="treatments.html">For patients</a>
        <a class="btn btn--ghost" href="partners.html">Partner with us</a>
      </div>
      <div class="hero-note">{icon('shield', '')}<span>Patients pay the hospital directly. We are paid by our hospital, hotel and travel partners.</span></div>
    </div>
    <div class="hero-card">
      <h4>One case, one manager</h4>
      <ul class="mini-list">
        <li><span class="num">1</span><span><b>You send the records.</b> Reports, scans and a short history, in any format.</span></li>
        <li><span class="num">2</span><span><b>A specialist replies.</b> Written opinion from a named surgeon, plus a line-by-line estimate.</span></li>
        <li><span class="num">3</span><span><b>We handle the rest.</b> Visa letter, flights, hotel near the hospital, interpreter.</span></li>
        <li><span class="num">4</span><span><b>And after.</b> Discharge papers in English, a teleconsult, a handover to your own doctor.</span></li>
      </ul>
      <a class="btn btn--primary" href="contact.html">Start a case</a>
      <p class="fine">Most opinions come back within 48 hours.</p>
    </div>
  </div>
</section>

<section class="stat-band">
  <div class="wrap stat-grid">
    <div class="stat"><b>{STATS['arrivals_2025']}</b><span>medical visa arrivals in 2025, per Bureau of Immigration figures reported to Parliament</span></div>
    <div class="stat"><b>{STATS['nabh']}</b><span>NABH-accredited hospitals, plus a few dozen with JCI accreditation</span></div>
    <div class="stat"><b>{STATS['market_2025']}</b><span>Indian medical travel market in 2025, projected to reach {STATS['market_2030']} by 2030</span></div>
    <div class="stat"><b>1 year</b><span>medical visa validity, multiple entry, since November 2026</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">The model</p>
      <h2>Three sides, one agreement</h2>
      <p class="lede">AEMEKA does not own hospitals, hotels or aircraft. We hold the agreements between them, and we manage the case that moves through all three.</p>
    </div>
    <div class="grid grid--3">{model_cards}</div>
    <div class="btn-row"><a class="btn btn--ghost" href="partners.html">How our partnerships work →</a></div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Services</p>
      <h2>What we actually do</h2>
      <p class="lede">Six services, each one a handover that usually goes wrong when a patient arranges treatment abroad alone.</p>
    </div>
    <div class="grid grid--3">{service_cards}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">All sections</p>
      <h2>Everything around the treatment</h2>
      <p class="lede">Ten more pages, each one a part of the trip that a patient usually ends up arranging alone.</p>
    </div>
    <div class="grid grid--4">{section_links}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Treatments</p>
      <h2>What patients come to India for</h2>
      <p class="lede">Twenty-two treatment guides, each with an indicative price range, a realistic hospital stay and the questions that decide the outcome.</p>
    </div>
    <div class="grid grid--4">{cards}</div>
    <div class="btn-row"><a class="btn btn--ghost" href="treatments.html">See all 22 treatments →</a></div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Costs</p>
      <h2>The same operation, three price tags</h2>
      <p class="lede">Indicative package ranges at accredited Indian hospitals, against published US and UK figures. We do not mark a hospital bill up; the estimate you receive is the hospital's.</p>
    </div>
    {table(["Procedure", "India", "United States", "United Kingdom", "Saving vs US"], cost_rows,
           "Source: India Care Bridge 2026 comparison table. Ranges are indicative package prices, not quotes. Implants, extended ICU and complications are usually extra.")}
    <div class="btn-row"><a class="btn btn--primary" href="costs.html">Full cost guide →</a></div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Where we operate</p>
      <h2>Eight cities, eight different strengths</h2>
      <p class="lede">We start with the hospital and the surgeon, then choose the city. Flight connections, climate and the length of stay decide the rest.</p>
    </div>
    <div class="grid grid--4">{dests}</div>
    <div class="btn-row"><a class="btn btn--ghost" href="destinations.html">Compare destinations →</a></div>
  </div>
</section>

<section class="section section--dark">
  <div class="wrap two-col two-col--wide">
    <div>
      <p class="eyebrow" style="color:#E9A17C">Standards</p>
      <h2>The standards we hold our partners to</h2>
      <p>India's medical travel sector is growing fast and is only partly regulated. A 2026 review of the sector found three persistent problems: treatment costs that are not transparent, intermediaries nobody oversees, and support that stops at the hospital gate.</p>
      <p>Every AEMEKA agreement addresses those three in writing. That is what a management company is for.</p>
      <div class="btn-row"><a class="btn btn--onDark" href="hospitals.html">How we check a hospital →</a></div>
    </div>
    <div>
      <ul class="list-check">
        <li style="color:#C9C5BE">Accreditation verified in the accreditor's own directory, with the check date on file.</li>
        <li style="color:#C9C5BE">A named surgeon and their personal volume for the procedure.</li>
        <li style="color:#C9C5BE">Written estimates with the exclusions listed, and a written complications policy.</li>
        <li style="color:#C9C5BE">Patient money goes to the hospital, never to an individual.</li>
        <li style="color:#C9C5BE">Discharge documents and imaging handed over in English before departure.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Platform</p>
      <h2>One record for the whole journey</h2>
      <p class="lede">We are building the system that makes the commercial model auditable: patient, partner and agent portals on a single case record.</p>
    </div>
    <div class="grid grid--3">{platform_cards}</div>
    <div class="btn-row"><a class="btn btn--ghost" href="platform.html">What the platform will do →</a></div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Questions</p>
      <h2>The ones patients and partners ask</h2>
      <p class="lede">Visa rules, what a package covers, whether insurance works, and what happens if something goes wrong.</p>
      <div class="btn-row"><a class="btn btn--ghost" href="faq.html">All questions →</a></div>
    </div>
    <div>{faq_block(FAQ[:4])}</div>
  </div>
</section>

{cta_band()}
"""
    schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "AEMEKA Hospitality",
        "description": "Healthcare management company arranging treatment, travel and accommodation for international patients in India.",
        "areaServed": "Worldwide",
        "address": {"@type": "PostalAddress", "addressLocality": "New Delhi", "addressCountry": "IN"},
    }
    return page("index.html",
                "AEMEKA Hospitality — Healthcare Travel to India, Managed End to End",
                "AEMEKA Hospitality arranges treatment at accredited Indian hospitals with the visa, flights, accommodation and aftercare around it, for patients and for hospital, hotel and travel partners.",
                body, "index.html", schema)


# ------------------------------------------------------------------ treatments index
def treatments():
    cards = "".join(t_card(t) for t in TREATMENTS)
    rows = [(t["name"], ("$" + t["india"]) if t["india"] != "on request" else "On request",
             ("$" + t["us"]) if t["us"] != "—" else "—",
             ("$" + t["uk"]) if t["uk"] != "—" else "—", t["hosp"], t["stay"]) for t in TREATMENTS]
    chips = "".join(f'<button class="pill pill--muted filter-btn" data-cat="{c}">{c}</button>' for c in
                    sorted({t["cat"] for t in TREATMENTS}))
    body = f"""
{page_hero("Treatments in India, with the numbers attached",
           "Twenty-two procedures, each with an indicative package range, a realistic hospital stay and the questions that decide the outcome. Prices are for accredited private hospitals and are indicative, not quotes.",
           [("index.html", "Home"), ("treatments.html", "Treatments")], "Treatments")}
<section class="section">
  <div class="wrap">
    <div class="tag-row" style="margin-bottom:2rem">
      <button class="pill filter-btn" data-cat="all" aria-pressed="true">All</button>
      {chips}
    </div>
    <div class="grid grid--3" id="treatmentGrid">{cards}</div>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">At a glance</p><h2>All treatments, one table</h2></div>
    {table(["Procedure", "India (USD)", "United States", "United Kingdom", "Hospital stay", "Stay in India"], rows,
           "Cost ranges: published 2026 comparison data for Indian private hospitals. US and UK figures are list or private prices. Implants, extended ICU, blood products and complications are commonly excluded from Indian packages; ask for the exclusions in writing.")}
    <div class="callout"><h4>Why ranges, not single prices</h4><p>The same bypass costs more at a Delhi tertiary centre than at a smaller city hospital, and the implant alone can move a knee replacement by $1,500. Treat any single number you see online, including ours, as a starting point for a written estimate.</p></div>
  </div>
</section>
{cta_band()}
"""
    return page("treatments.html", "Treatment Costs in India — 22 Procedures Compared | AEMEKA Hospitality",
                "Indicative costs for cardiac surgery, joint replacement, cancer treatment, transplants, IVF and more at accredited hospitals in India, compared with US and UK prices.",
                body, "treatments.html")


# ------------------------------------------------------------------ treatment detail
def treatment_detail(t):
    related = [x for x in TREATMENTS if x["cat"] == t["cat"] and x["slug"] != t["slug"]][:3]
    rel = "".join(t_card(x) for x in related)
    inc = "".join(f"<li>{i}</li>" for i in t["includes"])
    suit = "".join(f"<li>{i}</li>" for i in t["suited"])
    if t["india"] == "on request":
        cost_block = f"""
      <div class="callout callout--teal"><h4>Cost depends on the workup</h4><p>This is one of the treatments where a fixed price is a warning sign. {t['note']} Ask for a line-by-line estimate after the evaluation, and check the policy for complications before you commit.</p></div>"""
        rows = ""
    else:
        cost_block = table(["", "India", "United States", "United Kingdom"],
                           [["Package range (USD)", "$" + t["india"], "$" + t["us"], "$" + t["uk"]]],
                           "Indicative package range, not a quote. Implants, ICU days beyond the stated limit and complications are usually excluded.")
        rows = ""
    body = f"""
{page_hero(t['name'] + " in India",
           t['short'],
           [("index.html", "Home"), ("treatments.html", "Treatments"), (f"treatment-{t['slug']}.html", t['name'])],
           t['cat'])}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      {"".join("<p>" + p + "</p>" for p in t["intro"])}
      <h2>What a package usually covers</h2>
      <ul>{inc}</ul>
      <h2>Who it suits</h2>
      <ul>{suit}</ul>
      {cost_block}
      <div class="callout"><h4>Ask this before you pay</h4><p>{t['note']}</p></div>
      <h2>Planning the trip</h2>
      <p>Plan for <strong>{t['hosp']}</strong> in hospital and around <strong>{t['stay']}</strong> in India in total, including pre-operative tests and a review before you fly. Add two to three days for a long-haul flight, and do not book a return ticket you cannot change.</p>
      <p>Bring printed copies of your reports, your current medication in original packaging, and a companion if you can. Read <a href="process.html">the full journey</a> and <a href="visa.html">the visa guide</a> before booking flights.</p>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4 style="margin-bottom:.8rem">Get an estimate for this</h4>
        <p style="font-size:.9rem">Send your reports and we will come back with a named surgeon, a written estimate and a realistic timeline.</p>
        <dl class="key-facts" style="grid-template-columns:1fr 1fr;margin:1rem 0">
          <div><dt>India</dt><dd>{("$" + t["india"]) if t["india"] != "on request" else "On request"}</dd></div>
          <div><dt>Hospital stay</dt><dd>{t["hosp"]}</dd></div>
          <div><dt>Total stay</dt><dd>{t["stay"]}</dd></div>
          <div><dt>Category</dt><dd>{t["cat"]}</dd></div>
        </dl>
        <a class="btn btn--primary" href="contact.html" style="width:100%">Request an estimate</a>
        <p class="form-note">No fee, no obligation. We never ask for payment to a person.</p>
      </div>
    </aside>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Related</p><h2>Other {t['cat'].lower()} treatments</h2></div>
    <div class="grid grid--3">{rel}</div>
  </div>
</section>
{cta_band()}
"""
    return page(f"treatment-{t['slug']}.html",
                f"{t['name']} in India — Cost, Hospitals and Stay | AEMEKA Hospitality",
                f"{t['short']} Indicative cost {('$' + t['india']) if t['india'] != 'on request' else 'on request'}, hospital stay {t['hosp']}, total stay {t['stay']}.",
                body, "treatments.html")
