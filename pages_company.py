# -*- coding: utf-8 -*-
"""Partners and platform pages — the company side of the site."""
from site_data import PARTNER_TYPES, PLATFORM, SERVICES, SITE
from layout import page, cta_band, page_hero, icon


def partners():
    blocks = ""
    for i, (title, blurb, bullets) in enumerate(PARTNER_TYPES):
        anchor = ["hospitals", "hotels", "travel", "agents"][i]
        items = "".join(f"<li>{b}</li>" for b in bullets)
        blocks += f"""
    <article class="card" id="{anchor}" style="padding:1.8rem">
      <span class="region" style="font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:650">Partner track {i+1}</span>
      <h2 style="font-size:1.7rem;margin:.35rem 0 .6rem">{title}</h2>
      <p style="font-size:1rem">{blurb}</p>
      <h4 style="margin-top:1rem">What an agreement covers</h4>
      <ul class="list-check" style="font-size:.94rem">{items}</ul>
    </article>"""

    body = f"""
{page_hero("Partner with AEMEKA Hospitality",
           "We do not own hospitals, hotels or aircraft. We build the agreements that let a patient move through all three without falling between them, and we are paid when that journey completes.",
           [("index.html", "Home"), ("partners.html", "Partners")], "Partners")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>The model, in plain terms</h2>
      <p>AEMEKA is an asset-light healthcare management company. Revenue comes from fixed service and marketing fees agreed with the hospitals that treat our patients, and from commission agreements with the hotels that host them and the travel companies that fly them. There is no capital spend on buildings, beds or aircraft, which is why the company can scale across cities and source markets without raising infrastructure money.</p>
      <p>The patient pays the hospital directly, at the hospital's own price. We are paid by the partner, not by the patient, and we do not mark up a hospital bill or take a per-patient fee from a hospital. That is the whole of the commercial model, and it is on the website because patients ask, and because partners should know exactly what they are buying.</p>
      <div class="callout"><h4>What we bring to a partner</h4><p>Documented, pre-qualified cases with the clinical file complete before arrival; a named case manager on our side; predictable volume from defined source markets; and a settlement process that is audited monthly rather than argued over on WhatsApp.</p></div>
      <h2>How an agreement starts</h2>
      <ol>
        <li><strong>Scope.</strong> Which treatments, which cities, which patient groups, which source markets.</li>
        <li><strong>Commercials.</strong> A fixed service or marketing fee for hospitals; commission for hotels and travel partners. What it is calculated on, and when it is settled.</li>
        <li><strong>Standards.</strong> Accreditation evidence, the named clinical leads, the complication and complaint route.</li>
        <li><strong>Data.</strong> What patient information moves between us, who holds it, how long it is kept.</li>
        <li><strong>Pilot.</strong> A defined number of cases over 90 days, reviewed against the standards before it scales.</li>
      </ol>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4>Partner enquiry</h4>
        <p style="font-size:.92rem">Tell us which track you are on and what you deliver. We reply within two working days with the agreement outline and the documents we will ask for.</p>
        <ul class="mini-list" style="margin-top:.8rem">
          <li><span class="num">1</span><span>Hospitals &amp; clinics</span></li>
          <li><span class="num">2</span><span>Hotels &amp; serviced apartments</span></li>
          <li><span class="num">3</span><span>Travel companies &amp; airlines</span></li>
          <li><span class="num">4</span><span>Agents, insurers &amp; employers</span></li>
        </ul>
        <a class="btn btn--primary" href="contact.html" style="width:100%;margin-top:1rem">Start a conversation</a>
        <p class="form-note">No capital commitment. No exclusivity required.</p>
      </div>
    </aside>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Four tracks</p><h2>Who we sign with</h2>
    <p class="lede">Each track has its own terms, its own standards and its own settlement cycle. They share one case record.</p></div>
    <div class="grid" style="gap:1.4rem">{blocks}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Standards</p><h2>What we require before we send a patient</h2></div>
    <div class="grid grid--3">
      <div class="card"><div class="icon">{icon('shield')}</div><h3>Accreditation, checked</h3><p>Current NABH or JCI status verified in the accreditor's own directory, with the date we checked it recorded against the partner's file.</p></div>
      <div class="card"><div class="icon">{icon('doc')}</div><h3>Named clinicians</h3><p>A named surgeon or physician for each treatment line, with the volume they personally perform and the languages they work in.</p></div>
      <div class="card"><div class="icon">{icon('wallet')}</div><h3>Transparent pricing</h3><p>Written estimates with the exclusions listed, and a written policy for complications. A partner who cannot produce both does not go live.</p></div>
    </div>
  </div>
</section>

{cta_band("Building a hospital, hotel or travel partnership?",
          "Send the scope and the city. We will come back with the agreement outline, the standards we apply and the pilot terms.",
          ("contact.html", "Contact the partnerships team"),
          ("platform.html", "See the platform"))}
"""
    return page("partners.html", "Partner With Us — Hospitals, Hotels & Travel | AEMEKA Hospitality",
                "Commission and service agreements with accredited Indian hospitals, hotels and travel companies. How AEMEKA Hospitality builds and manages healthcare travel partnerships.",
                body, "partners.html")


def platform():
    items = "".join(f"""
      <div class="card"><div class="icon">{icon('clipboard')}</div><h3>{t}</h3><p>{d}</p></div>""" for t, d in PLATFORM)
    body = f"""
{page_hero("The Global Healthcare Management Platform",
           "Today AEMEKA runs on people and agreements. The platform we are building puts every case, partner, document and settlement into one system, so the company can grow without the coordination breaking.",
           [("index.html", "Home"), ("platform.html", "Platform")], "Platform")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>What it is</h2>
      <p>A single record for a patient journey that currently spans a hospital, a hotel, an airline, a visa office and a doctor in another country. Four portals sit on top of that record: patients, partners, agents and our own operations team.</p>
      <p>This is deliberately not a booking engine. Medical travel is a conversation before it is a transaction, and the platform's job is to make the conversation traceable: who has the file, what was quoted, what was approved, what was actually charged, and what happens next.</p>
      <div class="callout"><h4>Status</h4><p>The public website is live. The platform is in design: data model, roles and permissions, then the patient and admin portals first, because they carry the most risk and the most value. Partners and agents follow. No patient data will be stored until the security and consent design is reviewed.</p></div>
      <h2>What changes when the platform is built</h2>
      <p>Three things, in this order. Records stop living in email. Partners stop asking for status updates. And the company can be audited: every referral, every estimate and every settlement leaves a trail, which is what makes a fixed fee defensible to a hospital finance team.</p>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4>Built in this order</h4>
        <ul class="mini-list">
          <li><span class="num">1</span><span><b>Data model</b> — one case, many partners, many documents</span></li>
          <li><span class="num">2</span><span><b>Patient portal</b> — uploads, estimate, discharge papers</span></li>
          <li><span class="num">3</span><span><b>Admin panel</b> — pipeline, verification, settlement</span></li>
          <li><span class="num">4</span><span><b>Partner and agent portals</b> — status, statements, compliance</span></li>
          <li><span class="num">5</span><span><b>Integrations</b> — hospital, hotel and airline systems</span></li>
        </ul>
        <a class="btn btn--primary" href="contact.html" style="width:100%;margin-top:1rem">Talk to us about a pilot</a>
      </div>
    </aside>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Scope</p><h2>Six parts of the platform</h2></div>
    <div class="grid grid--3">{items}</div>
  </div>
</section>
<section class="section">
  <div class="wrap narrow center">
    <p class="eyebrow">For the team</p>
    <h2>Why it is worth building</h2>
    <p class="lede">A commercial model lives or dies on evidence. The platform is how AEMEKA proves, to a hospital and to a patient, that a case arrived complete, was quoted honestly and was settled correctly. That evidence is the product.</p>
  </div>
</section>
{cta_band()}
"""
    return page("platform.html", "Global Healthcare Management Platform | AEMEKA Hospitality",
                "The patient, partner, agent and admin portals AEMEKA Hospitality is building, and how a single case record changes the way healthcare travel is managed.",
                body, "platform.html")
