# -*- coding: utf-8 -*-
"""About, FAQ, contact, legal pages and 404."""
import json
from site_data import FAQ, SOURCES, STATS, TOP_SOURCES_2025, SITE
from layout import page, table, faq_block, cta_band, page_hero, icon


def about():
    src = "".join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{t}</a> — {d}</li>'
                  for t, d, u in SOURCES)
    body = f"""
{page_hero("A healthcare management company. Not a hospital, not a doctor.",
           "AEMEKA Hospitality arranges treatment at accredited Indian hospitals and manages everything around it: the opinion, the estimate, the visa, the journey, the stay and the aftercare. We are paid by our partners, not by patients.",
           [("index.html", "Home"), ("about.html", "About")], "About")}
<section class="section">
  <div class="wrap two-col">
    <div class="article">
      <h2>What we do</h2>
      <ul class="list-check">
        <li>Read your reports and route them to a surgeon who does your operation often</li>
        <li>Get a written opinion and a line-by-line estimate, with the exclusions named</li>
        <li>Check the hospital's current accreditation before we recommend it</li>
        <li>Coordinate the visa recommendation letter and the admission dates</li>
        <li>Arrange airport pickup, accommodation near the hospital, and an interpreter</li>
        <li>Book the follow-up teleconsultation before you leave India</li>
      </ul>
      <h2>What we do not do</h2>
      <ul class="list-check">
        <li>We do not diagnose, treat or give medical advice</li>
        <li>We do not take payment for treatment. You pay the hospital directly</li>
        <li>We do not promise outcomes, prices or visa approvals</li>
        <li>We do not work with commercial organ donors, ever</li>
      </ul>
      <h2>How the company is paid</h2>
      <p>Revenue comes from fixed service and marketing fees agreed with the hospitals that treat our patients, and from commission agreements with the hotels that host them and the travel companies that fly them. There is no capital spend on buildings or aircraft. Patients pay the hospital directly, at the hospital's own price, and pay us nothing for an opinion or an estimate. If a cheaper hospital is right for a case, we say so: a booking we should not have taken costs more than it earns.</p>
      <h2>Who we work with</h2>
      <p>Four partner tracks: hospitals and clinics, hotels and serviced apartments, travel companies and airlines, and agents, insurers and employers in source markets. Each agreement carries the same three requirements: verified accreditation, named clinicians and transparent pricing. The <a href="partners.html">partners page</a> sets out the terms.</p>
      <h2>Why India, and why now</h2>
      <p>Medical visa arrivals were {STATS['arrivals_2025']} in 2025, down from {STATS['arrivals_2023']} in 2023, according to Bureau of Immigration figures reported to Parliament in December 2026. The market is estimated at {STATS['market_2025']} and projected to reach {STATS['market_2030']} by 2030, both industry estimates cited by the government. Money on that scale attracts good hospitals and bad intermediaries in equal measure, which is the reason this site spends as much space on how to check a claim as on the claim itself.</p>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4>Where patients come from</h4>
        <p style="font-size:.9rem">Medical visa arrivals in 2025, by country (Bureau of Immigration, reported to Parliament December 2026).</p>
        <div class="table-wrap" style="border:0">
          <table style="min-width:0">
            <thead><tr><th>Country</th><th>Arrivals</th></tr></thead>
            <tbody>{"".join(f'<tr><td class="name">{c}</td><td>{n}</td></tr>' for c, n in TOP_SOURCES_2025[:10])}</tbody>
          </table>
        </div>
        <p class="form-note">Source: PIB release by the Ministry of Tourism, 21 December 2026, reporting Bureau of Immigration arrival figures to Parliament.</p>
      </div>
    </aside>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Sources</p><h2>Where our numbers come from</h2>
    <p class="lede">Every figure on this site traces to one of these. Where a source is an industry estimate rather than official data, we say so on the page that uses it.</p></div>
    <ul class="article">{src}</ul>
    <div class="callout"><h4>On the market-size figures</h4><p>The $8.7 billion 2025 figure and the $16.2 billion 2030 projection are industry estimates cited by the government, not audited accounts. Official data counts arrivals, not spending. Treat both numbers as directional.</p></div>
  </div>
</section>
{cta_band()}
"""
    return page("about.html", "About AEMEKA Hospitality — Global Healthcare Management",
                "How we work with international patients in India, what we do and do not do, how we are paid, and the government sources behind every figure on this site.",
                body, "about.html")


def faq():
    body = f"""
{page_hero("Questions patients ask us",
           "Visa, cost, quality, safety, insurance and what happens if something goes wrong. Short answers, with the caveats that matter.",
           [("index.html", "Home"), ("faq.html", "FAQ")], "FAQ")}
<section class="section">
  <div class="wrap narrow">
    {faq_block(FAQ)}
    <div class="callout callout--teal" style="margin-top:2rem"><h4>Something we have not answered?</h4><p>Write to us with your case and we will answer it directly, whether or not you end up travelling. <a href="contact.html">Contact us</a>.</p></div>
  </div>
</section>
{cta_band()}
"""
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
    }
    return page("faq.html", "Medical Tourism in India — Frequently Asked Questions | AEMEKA Hospitality",
                "Answers on India's medical visa, treatment costs, hospital accreditation, insurance, attendants, aftercare and what to do if something goes wrong.",
                body, "faq.html", schema)


def contact():
    body = f"""
{page_hero("Start a case, or start a partnership",
           "Patients: tell us the treatment and where you are writing from, and attach whatever reports you have; a phone photo of a printed page is fine. Partners: tell us your city and what you deliver. We reply within two working days.",
           [("index.html", "Home"), ("contact.html", "Contact")], "Contact")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div>
      <form class="form-card" id="enquiryForm" novalidate>
        <div class="field-row">
          <div class="field"><label for="name">Your name</label><input id="name" name="name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="country">Country you are writing from</label><input id="country" name="country" type="text" autocomplete="country-name" required></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="phone">Phone or WhatsApp</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="iam">I am writing as</label>
          <select id="iam" name="iam">
            <option>A patient or family member</option>
            <option>A hospital or clinic</option>
            <option>A hotel or serviced apartment</option>
            <option>A travel company or airline</option>
            <option>An agent, insurer or employer</option>
          </select>
        </div>
        <div class="field-row">
          <div class="field"><label for="treatment">Treatment you are considering</label>
            <select id="treatment" name="treatment">
              <option>Not sure yet</option>
              <option>Cardiac surgery</option>
              <option>Orthopaedics — knee, hip or spine</option>
              <option>Oncology</option>
              <option>Transplant</option>
              <option>Fertility / IVF</option>
              <option>Bariatric or digestive</option>
              <option>Urology</option>
              <option>Dental or cosmetic</option>
              <option>AYUSH / wellness</option>
            </select>
          </div>
          <div class="field"><label for="when">When could you travel?</label>
            <select id="when" name="when">
              <option>As soon as possible</option>
              <option>Within a month</option>
              <option>In 1–3 months</option>
              <option>Just researching</option>
            </select>
          </div>
        </div>
        <div class="field"><label for="message">Your case, in a few lines</label>
          <textarea id="message" name="message" placeholder="Diagnosis, what has been advised, what you have had done so far, and any condition that matters (diabetes, heart disease, blood thinners)."></textarea>
        </div>
        <div class="field"><label for="files">Reports, if you have them (optional)</label>
          <input id="files" name="files" type="file" multiple accept=".pdf,.jpg,.jpeg,.png,.webp,.heic">
          <p class="form-note">Up to 3 files, 8 MB each. A phone photo of a printed report is fine.</p>
        </div>
        <label class="check" for="consent">
          <input id="consent" name="consent" type="checkbox" required>
          <span>I agree to AEMEKA using these details to reply to my enquiry, as described in the <a href="consent.html">consent notice</a> and the <a href="privacy.html">privacy policy</a>.</span>
        </label>
        <div class="hp" aria-hidden="true"><label for="website">Website</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
        <button class="btn btn--primary" type="submit" id="formSubmit">Send enquiry</button>
        <p class="form-note" id="formNote">Your details are saved on our case desk so we can reply, and if you travel, coordinate your treatment. The <a href="consent.html">consent notice</a> says what we collect and who sees it.</p>
        <div id="formResult" class="form-result" role="status" aria-live="polite" hidden></div>
      </form>
      <div class="callout" style="margin-top:1.4rem"><h4>Please do not send payment details</h4><p>We never ask for card numbers, bank details or passwords, and we never ask you to transfer money to a person. Payment is made to the hospital, against a hospital receipt.</p></div>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4>What to send with your enquiry</h4>
        <ul class="mini-list">
          <li><span class="num">1</span><span>Latest discharge summary or consultation note</span></li>
          <li><span class="num">2</span><span>Imaging reports (MRI, CT, echo) — reports matter more than the films</span></li>
          <li><span class="num">3</span><span>Biopsy or histopathology report, if there is one</span></li>
          <li><span class="num">4</span><span>Recent blood work</span></li>
          <li><span class="num">5</span><span>Current medication list with doses</span></li>
        </ul>
        <hr style="margin:1.2rem 0">
        <h4 style="margin-bottom:.4rem">Reach us</h4>
        <p style="font-size:.92rem;margin-bottom:.4rem">{SITE['email']}</p>
        <!-- PHONE: no business number has been approved for the site yet. When one is, add it here as a line like: <p style="font-size:.92rem;margin-bottom:.4rem">+91 ...</p> -->
        <p class="form-note">We reply in English and Hindi. For Arabic, French, Swahili and Bengali we use an interpreter.</p>
      </div>
    </aside>
  </div>
</section>
"""
    return page("contact.html", "Contact AEMEKA Hospitality — Patients & Partners",
                "Send your medical reports for a specialist opinion and a written estimate, or contact the partnerships team about a hospital, hotel or travel agreement.",
                body, "contact.html")


LEGAL_WRAP = '<section class="section"><div class="wrap narrow article">%s</div></section>'


def privacy():
    body = page_hero("Privacy policy",
                     "What we collect, why we collect it, who sees it and how long we keep it.",
                     [("index.html", "Home"), ("privacy.html", "Privacy")]) + LEGAL_WRAP % """
<!-- INTERIM CONTACT: sushen6000@gmail.com is the operator's own address, used here because no address for the site has been approved yet. When one is, replace every occurrence on this page and on consent.html, and remove this comment. -->
<p><em>Last updated 1 January 2027.</em></p>
<h2>What we collect</h2>
<p>When you send the enquiry form we collect your name, the country you are writing from, your email address, your phone or WhatsApp number if you give one, who you are writing as (a patient, a hospital, a hotel, a travel company, an agent), the treatment you are considering, when you could travel, and the description of your case. You can attach up to three files, usually medical reports; the form accepts PDF, JPG, PNG, WebP and HEIC up to 8 MB each. Medical records are sensitive personal data and we treat them as such.</p>
<p>With the enquiry we also record the date and time you sent it, the version of the consent wording you agreed to, a reference number such as AEM-2026-0001, and the IP address and browser your submission came from.</p>
<h2>Where it is stored</h2>
<p>The form sends your details to our case desk, a server we run, and the enquiry is written into a database as a case record. The reports you attach are stored in that database too, not on a public link and not in an email inbox. The server is hosted by Render and the database by Neon; they hold the data for us. If the form cannot reach the server, nothing is saved and the page says so.</p>
<h2>Why we collect it</h2>
<p>To obtain a specialist opinion and a cost estimate for you, and to coordinate your treatment if you decide to travel. Nothing else.</p>
<h2>Who sees it</h2>
<p>Our own case team: staff with an administrator or case-handler account can open any case. A hospital or clinic sees the case we assign to it, which means the patient summary, the treatment, the diagnosis, the reports and its own estimate, and it cannot see another hospital's cases. An agent in your country who referred a case sees that it exists and what stage it has reached, without clinical detail, documents or hospital pricing. We do not sell your data, and we do not share it with advertisers. If we approach more than one hospital for an opinion, we tell you which ones.</p>
<p>Every time someone on our side opens or changes a case, the case desk writes an entry to an audit log with the account, the time and the action.</p>
<h2>How long we keep it</h2>
<p>We keep a case while we are handling the enquiry, and after that until you ask us to delete it. Nothing deletes records on a timer: when a case closes, the case desk records a review date about two years later so that our team can look at it, and that review is done by a person. Until the record is deleted, it stays. So there is no date by which your record disappears on its own, and you should not wait for one.</p>
<h2>Asking for a copy, a correction or a deletion</h2>
<p>You can ask for a copy of what we hold, ask us to correct it, or ask us to delete it. Write to <a href="mailto:sushen6000@gmail.com">sushen6000@gmail.com</a> and include your reference number if you have it, or the name and email address you used. Deleting means the case record and the reports attached to it are removed from our database. We aim to reply within 30 days.</p>
<h2>Cookies and tracking</h2>
<p>This site sets no advertising or tracking cookies and runs no analytics script. Two things do reach another server: the fonts come from Google Fonts, so Google receives your IP address when a page opens, and the enquiry form posts what you typed to our case desk. The form does not open your own email application; it saves your enquiry in our database as described above.</p>
<h2>International transfers</h2>
<p>Your reports travel from your country to India, and to the server and database that hold the case. That transfer is the point of the service, and we only make it after you send us the records yourself.</p>
<p>The short version, at the point where you tick the box, is the <a href="consent.html">consent notice</a>.</p>
"""
    return page("privacy.html", "Privacy policy | AEMEKA Hospitality",
                "What data we collect from international patients, why, who sees it, how long we keep it and how to have it deleted.",
                body, "")


def consent():
    body = page_hero("Consent notice",
                     "What you are agreeing to when you send the enquiry form, in plain words.",
                     [("index.html", "Home"), ("consent.html", "Consent notice")]) + LEGAL_WRAP % """
<!-- INTERIM CONTACT: sushen6000@gmail.com is the operator's own address, used here because no address for the site has been approved yet. When one is, replace every occurrence on this page and on privacy.html, and remove this comment. -->
<p><em>Last updated 1 January 2027. This is the short version. The <a href="privacy.html">privacy policy</a> has the detail.</em></p>
<h2>What you are agreeing to</h2>
<p>When you tick the box and send the enquiry form, you agree that AEMEKA Hospitality may use the details you gave us to answer your enquiry: your name, country, email address, phone or WhatsApp number, the treatment you are asking about, when you could travel, and the description of your case. If you attach reports, you agree that we may read them and send them to a hospital or specialist for an opinion.</p>
<h2>Why we need them</h2>
<p>Without a name and a way to reach you we cannot reply. Without the treatment and the reports, a specialist cannot say what is possible or what it would cost.</p>
<h2>Where they are kept</h2>
<p>Your enquiry is saved as a case on our case desk: a server and a database we run with two hosting providers, Render and Neon. The reports you upload are saved in the same database. The record stays there until you ask us to delete it.</p>
<h2>Who sees it</h2>
<p>Our case team, which means staff with an administrator or case-handler account. The hospitals and specialists we approach for your opinion, who see the case we assign to them. If an agent in your country referred your case, that agent sees that the case exists and what stage it has reached, but not your reports or the hospital's pricing. We do not sell your details and we do not share them with advertisers.</p>
<h2>Withdrawing consent</h2>
<p>You can withdraw consent at any time. Email <a href="mailto:sushen6000@gmail.com">sushen6000@gmail.com</a> and say that you withdraw it. We stop working the case, and we delete the case record and the reports attached to it. If you would rather we kept the record but stopped contacting you, say that instead and we will do that.</p>
<h2>If something goes wrong</h2>
<p>If you think we have handled your details badly, email <a href="mailto:sushen6000@gmail.com">sushen6000@gmail.com</a> with "Complaint" in the subject and tell us what happened. We will look into it and reply. If the complaint is about how a hospital handled the reports we sent it, tell us as well and we will take it up with them.</p>
"""
    return page("consent.html", "Consent notice | AEMEKA Hospitality",
                "What you agree to when you send the AEMEKA enquiry form: what is collected, why, who sees it, how to withdraw consent and how to complain.",
                body, "")



def terms():
    body = page_hero("Terms of service",
                     "The basis on which we provide facilitation, and the limits of what we promise.",
                     [("index.html", "Home"), ("terms.html", "Terms")]) + LEGAL_WRAP % """
<p><em>Last updated 29 December 2026.</em></p>
<h2>What we are</h2>
<p>We are a facilitation and coordination service. We are not a hospital, clinic or medical practice, and we do not employ the doctors who treat you. Medical care is provided by the hospital and its clinicians, under their own terms and their own responsibility.</p>
<h2>Opinions and estimates</h2>
<p>An opinion we pass on is the opinion of the specialist who gave it. An estimate is an estimate: it is based on the information you send, and it can change once the hospital examines you in person. We do not guarantee any price, outcome or waiting time.</p>
<h2>Fees</h2>
<p>We do not charge patients for an opinion or an estimate. We are paid by the hospital when a patient travels. Treatment costs are paid by you directly to the hospital.</p>
<h2>Visas</h2>
<p>We help you assemble the documents. Visa decisions belong to the Government of India, and no facilitator can influence them.</p>
<h2>Liability</h2>
<p>To the extent the law allows, our liability for any claim arising from this service is limited to the fees we actually received for that case. Nothing here excludes liability that cannot lawfully be excluded.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of India, and disputes are subject to the jurisdiction of the Indian courts at the company's registered office.</p>
"""
    return page("terms.html", "Terms of service | AEMEKA Hospitality",
                "The basis on which we provide medical travel facilitation, what we do not promise, and the limits of our liability.",
                body, "")



def disclaimer():
    body = page_hero("Medical disclaimer",
                     "This site is information, not medical advice.",
                     [("index.html", "Home"), ("disclaimer.html", "Medical disclaimer")]) + LEGAL_WRAP % """
<h2>No doctor-patient relationship</h2>
<p>Reading this site, or writing to us, does not create a doctor-patient relationship. We do not diagnose conditions, prescribe treatment or advise you to have or not have an operation. Decisions about your health belong to you and a qualified doctor who has examined you.</p>
<h2>Information can be out of date</h2>
<p>Visa rules, prices and accreditation status change. The figures on this site are dated where they appear, and every one of them should be re-checked with the hospital or the government source before you act on it.</p>
<h2>Cost ranges are not quotes</h2>
<p>Every price on this site is an indicative package range for an accredited private hospital. It is not an offer. Only a written estimate from the hospital, after it has seen your records, is a price.</p>
<h2>Emergencies</h2>
<p>If you have chest pain, difficulty breathing, severe bleeding, sudden weakness or any other emergency symptom, contact your local emergency service immediately. Do not wait for a reply from us.</p>
<h2>Second opinions</h2>
<p>We encourage you to seek a second opinion, in your own country as well as in India. A good surgeon will not object to it.</p>
"""
    return page("disclaimer.html", "Medical disclaimer | AEMEKA Hospitality",
                "This site is general information, not medical advice. No doctor-patient relationship is created, and cost ranges are not quotes.",
                body, "")



def not_found():
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a></div>
  <h1>That page has moved or never existed.</h1>
  <p>Try one of these instead.</p>
  <div class="btn-row">
    <a class="btn btn--primary" href="index.html">Home</a>
    <a class="btn btn--ghost" href="treatments.html">Treatments</a>
    <a class="btn btn--ghost" href="costs.html">Costs</a>
    <a class="btn btn--ghost" href="contact.html">Contact</a>
  </div>
</div></section>
"""
    return page("404.html", "Page not found | AEMEKA Hospitality", "That page does not exist.", body, "")
