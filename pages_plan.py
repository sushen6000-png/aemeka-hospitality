# -*- coding: utf-8 -*-
"""Destinations, costs, hospitals, process, visa and wellness pages."""
from site_data import TREATMENTS, DESTINATIONS, HOSPITAL_GROUPS, STATS
from layout import page, table, faq_block, cta_band, page_hero, icon


def destinations():
    blocks = ""
    for d in DESTINATIONS:
        st = "".join(f"<li>{s}</li>" for s in d["strengths"])
        blocks += f"""
    <article class="card" id="{d['slug']}" style="padding:1.8rem">
      <span class="region" style="font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:650">{d['region']}</span>
      <h2 style="font-size:1.9rem;margin:.3rem 0 .5rem">{d['city']}</h2>
      <p style="font-size:1rem">{d['blurb']}</p>
      <div class="two-col" style="gap:1.5rem;margin-top:.6rem">
        <div><h4>Strongest for</h4><ul>{st}</ul></div>
        <div><h4>Getting there and staying</h4><p style="font-size:.92rem">{d['practical']}</p></div>
      </div>
    </article>"""
    body = f"""
{page_hero("Where to have your treatment",
           "Every major Indian hub has accredited hospitals. What differs is the depth of a specialty, the flight connections and how comfortable the city is for a six-week recovery.",
           [("index.html", "Home"), ("destinations.html", "Destinations")], "Destinations")}
<section class="section">
  <div class="wrap">
    <div class="callout callout--teal"><h4>Choose the hospital first, the city second</h4><p>The city does not treat you. Pick the surgeon and the hospital on outcomes and volume for your procedure, then check whether the city works for your family: direct flights, climate during your recovery, and the cost of a month of accommodation.</p></div>
    <div class="grid" style="gap:1.4rem;margin-top:2rem">{blocks}</div>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Reality check</p><h2>What a month in an Indian city is actually like</h2></div>
    <div class="grid grid--3">
      <div class="card"><h3>Traffic and distance</h3><p>Hospitals are rarely next to hotels in the way maps suggest. A 6 km drive can take 40 minutes. Choose accommodation within 3 km of the hospital, not across the city.</p></div>
      <div class="card"><h3>Food and water</h3><p>Bottled or filtered water only, including for brushing teeth in the first weeks. Hospital dietitians will plan around your restrictions; tell them about allergies and fasting days.</p></div>
      <div class="card"><h3>Family support</h3><p>Most hospitals allow one attendant in the room. For longer stays, serviced apartments near the hospital are cheaper than hotels and much better for a family.</p></div>
    </div>
  </div>
</section>
{cta_band("Not sure which city fits your case?",
          "Tell us the treatment and where you are flying from. We will shortlist two or three hospitals with the right specialty and the easiest connections.")}
"""
    return page("destinations.html", "Best Cities in India for Medical Treatment | AEMEKA Hospitality",
                "Delhi NCR, Mumbai, Chennai, Bengaluru, Hyderabad, Kochi, Jaipur and Ahmedabad compared: specialties, hospitals, flights and what a recovery stay is like.",
                body, "destinations.html")


def costs():
    rows = [(t["name"], ("$" + t["india"]) if t["india"] != "on request" else "On request",
             ("$" + t["us"]) if t["us"] != "—" else "—",
             ("$" + t["uk"]) if t["uk"] != "—" else "—", t["stay"]) for t in TREATMENTS]
    trip_rows = [
        ("Return flight, regional (Gulf, South Asia, Africa)", "$250 – 700", "Book after the hospital confirms dates"),
        ("Return flight, long-haul (Europe, Americas, Australia)", "$700 – 1,500", "Refundable or changeable fare"),
        ("Hotel or serviced apartment", "$35 – 150 / night", "Cheaper by the month; stay near the hospital"),
        ("Food and local transport", "$20 – 45 / day", "Includes the attendant"),
        ("Medical visa and e-visa fees", "$25 – 120", "Varies by nationality; check the official portal"),
        ("Travel insurance with medical cover", "$50 – 250", "Declare the treatment you are travelling for"),
        ("Interpreter (if needed)", "$15 – 40 / day", "Most hospitals provide one free"),
        ("Contingency reserve", "15 – 25% of the treatment quote", "Complications, extra ICU days, a changed flight"),
    ]
    body = f"""
{page_hero("What treatment in India really costs",
           "Package ranges for 22 procedures, what those packages include, and the trip costs that patients forget to budget for.",
           [("index.html", "Home"), ("costs.html", "Costs")], "Costs")}
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Treatment</p><h2>Procedure by procedure</h2>
    <p class="lede">Indicative package ranges in US dollars at accredited private hospitals. The same operation can cost 30–40% less in a smaller city, and 20% more at the country's best-known centres.</p></div>
    {table(["Procedure", "India (USD)", "United States", "United Kingdom", "Stay in India"], rows,
           "Source: published 2026 comparison data (India Care Bridge) for Indian private hospitals; US and UK figures are list or private prices. Ranges exclude implants where stated, extended ICU, blood products and complications.")}
    <div class="callout"><h4>Read the range, not the bottom line</h4><p>A quote at the bottom of a range usually means a smaller hospital, an older implant, or a package that ends the day you are discharged. Ask what changes between the low and high figure for your case.</p></div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Inside the quote</p>
      <h2>What is usually included</h2>
      <ul class="list-check">
        <li>Surgeon, anaesthetist and operating theatre charges</li>
        <li>Hospital stay for a stated number of days, in a stated room category</li>
        <li>Standard consumables and routine medication during the stay</li>
        <li>Pre-operative tests done at the hospital</li>
        <li>One review consultation before discharge</li>
      </ul>
    </div>
    <div>
      <p class="eyebrow">The gaps</p>
      <h2>What usually is not</h2>
      <ul class="list-check">
        <li>Implants priced above the package grade (very common in orthopaedics and cardiology)</li>
        <li>ICU days beyond the number stated</li>
        <li>Blood products, and drugs bought outside the hospital pharmacy</li>
        <li>Complications, re-operation, extended stay, readmission</li>
        <li>Physiotherapy after discharge, and all follow-up once you leave India</li>
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">The trip</p><h2>What the operation does not include</h2>
    <p class="lede">Patients budget the surgery and forget the month around it. These are planning ranges, not quotes; check current prices for your route and dates.</p></div>
    {table(["Item", "Typical range", "Notes"], trip_rows, "Planning estimates for 2026. Flight and hotel prices move; book refundable fares until the hospital confirms your dates.")}
  </div>
</section>

<section class="section section--dark">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow" style="color:#E9A17C">Paying</p>
      <h2>Money, insurance and the one rule that matters</h2>
      <p>Most international insurers do not have direct-billing arrangements with Indian hospitals. You pay, then claim. Ask your insurer for pre-authorisation before you travel and confirm the hospital will issue itemised bills, or the claim will be refused.</p>
      <p><strong style="color:#fff">Pay the hospital directly.</strong> Cards, wire transfer, or foreign cash against a hospital receipt. Never hand cash to an individual facilitator, and never pay a deposit to a personal account.</p>
    </div>
    <div>
      <ul class="list-check">
        <li style="color:#C9C5BE">Get the estimate in writing, on hospital letterhead, with the implant brand named.</li>
        <li style="color:#C9C5BE">Confirm the exchange-rate basis and whether GST applies to your bill.</li>
        <li style="color:#C9C5BE">Ask for a single point of contact in the hospital's international office.</li>
        <li style="color:#C9C5BE">Keep every invoice, discharge summary and payment receipt for your insurer.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Perspective</p><h2>Is the saving still worth it after the trip?</h2></div>
    <div class="grid grid--3">
      <div class="card"><h3>Yes, for surgery</h3><p>A $7,000 bypass against a $100,000 US bill leaves room for flights, a month of hotel and a companion, several times over.</p></div>
      <div class="card"><h3>Usually, for mid-size procedures</h3><p>A $2,000 gallbladder operation against $18,000 still saves money, but the trip cost is a bigger share. Come for the treatment, not only the saving.</p></div>
      <div class="card"><h3>Rarely, for small procedures</h3><p>Dental work and cosmetic fixes are cheaper at home once you count flights. Unless you are combining it with a trip you wanted anyway.</p></div>
    </div>
  </div>
</section>
{cta_band("Get a line-by-line estimate for your case",
          "Send the reports. You will get a written estimate with the exclusions spelled out, so you can compare it with your options at home.")}
"""
    return page("costs.html", "Cost of Treatment in India 2026 — Full Price Guide | AEMEKA Hospitality",
                "Indicative costs for 22 procedures in India, what packages include and exclude, trip costs patients forget, and how payment and insurance work.",
                body, "costs.html")


def hospitals():
    rows = [[g, loc, spec] for g, loc, spec in HOSPITAL_GROUPS]
    body = f"""
{page_hero("How to choose a hospital in India",
           "Accreditation, surgeon volume and intensive-care capacity decide the outcome. Brand recognition does not.",
           [("index.html", "Home"), ("hospitals.html", "Choosing a hospital")], "Standards")}
<section class="section">
  <div class="wrap two-col">
    <div class="article">
      <h2>Two accreditations that matter</h2>
      <p><strong>NABH</strong> is India's national hospital accreditation, run by a board of the Quality Council of India. The government puts the count at over {STATS['nabh']} accredited hospitals, and the public directory lets you check any hospital by name, city or accreditation number.</p>
      <p><strong>JCI</strong> is the international standard from the United States. Far fewer Indian hospitals hold it, and accreditation runs on a three-year cycle, so a badge from five years ago may no longer be current.</p>
      <p>Neither badge tells you whether the surgeon operating on you is good at your particular operation. That is a separate question, and it has a number for an answer.</p>
      <div class="callout"><h4>Verify, do not trust a logo</h4><p>Hospital websites and brochures display accreditation logos long after they lapse. Check the hospital's current status in the <a href="https://nabh.co/find-a-healthcare-organisation/" rel="nofollow noopener" target="_blank">NABH directory</a> and, for JCI, in the Joint Commission International directory. Five minutes, and it settles the question.</p></div>

      <h2>Ten questions to ask before you commit</h2>
      <ol>
        <li>Who exactly will operate on me, and how many of this procedure did they do last year?</li>
        <li>Is the hospital currently NABH or JCI accredited, and can you send the certificate?</li>
        <li>How many intensive-care beds does the hospital have, and what is the nurse-to-patient ratio in ICU?</li>
        <li>What is the implant brand and model, and is it inside the quoted price?</li>
        <li>How many ICU days are included, and what does an extra day cost?</li>
        <li>What happens, financially, if there is a complication or a second operation?</li>
        <li>Which parts of the bill are paid to the hospital and which to a third party?</li>
        <li>Who is my contact in the international patient office, with a direct number?</li>
        <li>What is the readmission rate for this procedure, and the infection rate for this ward?</li>
        <li>Will I get the operative notes, imaging and histopathology before I fly home?</li>
      </ol>
      <p>Any hospital that cannot answer the first, fourth and sixth in writing is telling you something useful.</p>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4>We check before we recommend</h4>
        <p style="font-size:.92rem">Before we send a patient to any hospital we confirm its current accreditation, the operating surgeon's volume for that procedure, and the exclusions in the estimate.</p>
        <a class="btn btn--primary" href="contact.html" style="width:100%;margin-top:.6rem">Ask us to check one</a>
      </div>
    </aside>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Examples</p><h2>Hospital groups international patients most often consider</h2>
    <p class="lede">These are well-known multi-specialty groups, listed as a starting point for your own research. Inclusion is not a recommendation, and accreditation status must be checked in the directories above before you rely on it.</p></div>
    {table(["Group", "Main cities", "Known for"], rows, "Editorial list compiled December 2026. No hospital pays to appear here, and nothing here is ranked or scored.")}
    <p class="fine" style="margin-top:1rem;max-width:80ch"><strong>Disclosure.</strong> AEMEKA has or is seeking commercial agreements with hospitals in India, including some named on this page. No hospital pays to appear in this list, but you should know that the company publishing it can be paid by hospitals it names. Check accreditation in the directories above, and get the estimate from the hospital itself.</p>
    <div class="callout"><h4>Smaller cities, same surgeons</h4><p>Many of the best outcomes come from 100–300 bed specialty hospitals in Jaipur, Kochi, Coimbatore and Ahmedabad, where the senior surgeon operates on every case rather than supervising a team. They are often 20–30% cheaper than the metro brands.</p></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Red flags</p><h2>Walk away if you hear these</h2></div>
    <div class="grid grid--3">
      <div class="card"><h3>"We have a ready donor"</h3><p>Commercial organ sale is illegal in India. Any offer of a paid or unrelated donor is a crime and a danger to you.</p></div>
      <div class="card"><h3>"Pay the deposit to my account"</h3><p>Money goes to the hospital, against a hospital receipt. Never to an individual, whatever the discount offered.</p></div>
      <div class="card"><h3>"Fixed price, all complications included"</h3><p>No hospital can promise that. A quote with no exclusions listed is a quote that has not been thought through.</p></div>
      <div class="card"><h3>"No need for a second opinion"</h3><p>Every good surgeon welcomes one. A facilitator who discourages it is protecting the booking, not you.</p></div>
      <div class="card"><h3>"The doctor will see you after you arrive"</h3><p>You should have a written opinion and an estimate before you buy a ticket. Not after.</p></div>
      <div class="card"><h3>"Insurance will cover everything"</h3><p>Ask your own insurer. Most international policies reimburse after the fact, and pre-existing conditions are commonly excluded.</p></div>
    </div>
  </div>
</section>
{cta_band()}
"""
    return page("hospitals.html", "Best Hospitals in India for International Patients | AEMEKA Hospitality",
                "NABH and JCI accreditation explained, ten questions to ask a hospital, hospital groups to consider and the red flags that should stop a booking.",
                body, "hospitals.html")


def process():
    stages = [
        ("1", "Send your records", "Discharge summaries, imaging on CD or as files, biopsy reports, blood work, current medication and a two-line history. A phone photo of a printed report is enough to start.", "Day 0"),
        ("2", "Specialist opinion", "A named surgeon reviews the file and writes an opinion: diagnosis confirmed, operation proposed, alternatives named. Ask questions; this stage is free.", "1–3 days"),
        ("3", "Written estimate", "Line by line, with implant brand, ICU days included and the exclusions listed. Compare it with a second hospital if the case is complex.", "3–7 days"),
        ("4", "Visa", "The hospital issues a visa recommendation letter. You apply for the medical visa (M-1) and an attendant visa (M-2) online. Allow 5–10 working days.", "1–2 weeks"),
        ("5", "Travel booked", "Fly in 2–3 days before the admission date for tests. Book a changeable return: discharge dates move.", "2–4 weeks"),
        ("6", "Treatment", "Admission, surgery, ward or ICU, physiotherapy. Keep a folder with every bill and report as it is issued.", "As scheduled"),
        ("7", "Discharge and review", "Discharge summary, medication list, imaging and operative notes in English. One review consultation before you fly.", "1–3 days"),
        ("8", "Home and follow-up", "Teleconsult at 2–6 weeks. Send the operative notes to your own doctor. Continue physiotherapy or medication exactly as prescribed.", "Ongoing"),
    ]
    rows = [[a, b, c] for a, b, c, _ in stages]
    docs = ["Passport valid for at least six months", "Recent passport photographs", "Medical reports, scans and biopsy results",
            "Hospital invitation or visa recommendation letter", "Proof of funds or insurance", "Return flight booking",
            "List of current medicines with doses", "Allergies and past operations, in writing", "Blood group and vaccination record",
            "Contact details of your doctor at home"]
    body = f"""
{page_hero("The journey, step by step",
           "What happens from the first message to the follow-up consultation at home, with realistic timings.",
           [("index.html", "Home"), ("process.html", "The journey")], "How it works")}
<section class="section">
  <div class="wrap">
    {table(["Stage", "What happens", "Typical time"], rows, "Timings assume a routine case. Oncology and transplant cases take longer, because staging, donor workup and committee approval come first.")}
  </div>
</section>
<section class="section section--sand">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Documents</p>
      <h2>What to bring</h2>
      <ul class="list-check">{"".join(f"<li>{d}</li>" for d in docs)}</ul>
      <p>Bring printed copies as well as digital ones. Indian hospitals still run on paper for consent, admission and discharge.</p>
    </div>
    <div>
      <p class="eyebrow">Practical</p>
      <h2>Things patients wish they had known</h2>
      <ul class="list-check">
        <li>Buy a local SIM at the airport; hospital Wi-Fi is unreliable and you will need to call home.</li>
        <li>Bring a power bank and a universal adapter. Indian sockets are type C, D and M.</li>
        <li>Pack loose clothing that opens at the front, and slip-on shoes, for after surgery.</li>
        <li>Bring your own medication for a week longer than planned, in original packaging with the prescription.</li>
        <li>Keep $200–300 in cash for small expenses; cards work in hospitals and hotels, less so elsewhere.</li>
        <li>Give a family member at home the hospital's address, your ward number and the international desk's number.</li>
      </ul>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Aftercare</p><h2>The part most patients get wrong</h2>
      <p class="lede">Weak follow-up is the most common complaint about medical travel to India, and it is the easiest problem to prevent. Fix it before you fly home.</p></div>
    <div class="grid grid--3">
      <div class="card"><div class="icon">{icon('doc')}</div><h3>Get the paperwork</h3><p>Discharge summary, operative notes, implant card, histopathology and imaging, all in English and on a USB stick. Without these your doctor at home is working blind.</p></div>
      <div class="card"><div class="icon">{icon('chat')}</div><h3>Book the teleconsult</h3><p>Schedule a video review at two to six weeks before you leave India. Confirm the fee and who you will speak to.</p></div>
      <div class="card"><div class="icon">{icon('clock')}</div><h3>Know the warning signs</h3><p>Fever, wound discharge, breathlessness, chest pain, reduced urine output. Ask the surgeon which symptoms mean "call the hospital now" and which mean "go to your local emergency room".</p></div>
    </div>
  </div>
</section>
{cta_band()}
"""
    return page("process.html", "Medical Travel to India — Step by Step Process | AEMEKA Hospitality",
                "The full journey for an international patient in India: specialist opinion, written estimate, medical visa, treatment, discharge and follow-up care at home.",
                body, "process.html")


def visa():
    body = f"""
{page_hero("The medical visa, explained",
           "India overhauled its visa system in November 2026. Medical visas now default to one year with multiple entries, and the e-medical visa covers nationals of 171 countries.",
           [("index.html", "Home"), ("visa.html", "Visa")], "Visa")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>The four codes that matter</h2>
      <p>Under the revised framework, medical travel has four dedicated visa codes:</p>
      <dl class="key-facts">
        <div><dt>M-1</dt><dd>The patient, for conventional treatment</dd></div>
        <div><dt>M-2</dt><dd>The attendant travelling with an M-1 patient</dd></div>
        <div><dt>M-3</dt><dd>The patient, for AYUSH treatment</dd></div>
        <div><dt>M-4</dt><dd>The attendant travelling with an M-3 patient</dd></div>
      </dl>
      <p>The key change for patients: medical visas now carry a <strong>default one-year validity with multiple entries</strong>, replacing the earlier rule of 60 days with triple entry. The e-medical visa follows the same terms, and is available to nationals of <strong>171 countries</strong>.</p>
      <p><strong>Check the portal before you apply.</strong> The Ministry of Home Affairs said the visa systems were being updated to the new framework by the end of the year, so the form, the fee and the entry rules shown on the official portal can change at short notice. Confirm the current terms on <a href="https://indianvisaonline.gov.in/evisa/tvoa.html" rel="nofollow noopener" target="_blank">indianvisaonline.gov.in</a> before you pay anything, here or anywhere else.</p>
      <p>An attendant visa is issued alongside the patient's visa and runs co-terminus with it. Hospitals usually recommend one attendant for a routine case and two for a transplant or a paediatric patient.</p>

      <h2>How to apply</h2>
      <ol>
        <li><strong>Get the hospital letter first.</strong> You need an invitation or visa recommendation letter from the hospital where you will be treated, naming the treatment and the expected dates.</li>
        <li><strong>Apply online.</strong> Use the Government of India portal, <a href="https://indianvisaonline.gov.in/evisa/tvoa.html" rel="nofollow noopener" target="_blank">indianvisaonline.gov.in</a>, or your nearest Indian mission for a regular medical visa.</li>
        <li><strong>Upload the documents.</strong> Passport page, photograph, the hospital letter, and your medical reports.</li>
        <li><strong>Pay the fee and wait for the ETA.</strong> E-visas typically arrive by email within a few working days. Print the ETA and carry it.</li>
        <li><strong>Fly and get stamped.</strong> The e-visa is stamped at immigration on arrival.</li>
      </ol>
      <div class="callout"><h4>Beware look-alike visa sites</h4><p>Indian missions warn repeatedly about fraudulent websites that charge a fee to fill in the same government form. The only official e-visa portal is <strong>indianvisaonline.gov.in</strong>. A hospital or facilitator may help you fill the form; nobody can issue the visa except the Government of India.</p></div>

      <h2>Changing hospitals, extending, and bringing family</h2>
      <p>A change of hospital or place of treatment can be endorsed on your existing visa by the FRRO/FRO on a case-by-case basis, on production of a medical certificate from a recognised hospital. Extensions for longer treatment are handled by the same office.</p>
      <p>Short-duration medical treatment, including AYUSH treatment, is also permitted on a tourist visa. For anything involving surgery or a hospital stay, the medical visa is the safer route: it avoids questions at immigration and allows extension.</p>

      <h2>Documents to carry</h2>
      <ul>
        <li>Passport with at least six months' validity and two blank pages</li>
        <li>Printed ETA or visa, and the hospital invitation letter</li>
        <li>Medical reports, scans and the treating doctor's referral, in English</li>
        <li>Return or onward ticket, and proof of funds</li>
        <li>For the attendant: proof of relationship, and the same hospital letter</li>
      </ul>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4>Visa recommendation letter</h4>
        <p style="font-size:.92rem">The hospital issues it after you accept the treatment plan and the estimate. We coordinate that step and check the dates line up with your admission.</p>
        <ul class="mini-list" style="margin-top:.8rem">
          <li><span class="num">1</span><span>Treatment plan agreed</span></li>
          <li><span class="num">2</span><span>Hospital issues the letter</span></li>
          <li><span class="num">3</span><span>You apply for M-1 and M-2</span></li>
          <li><span class="num">4</span><span>ETA arrives by email</span></li>
        </ul>
        <a class="btn btn--primary" href="contact.html" style="width:100%;margin-top:1rem">Start the process</a>
      </div>
    </aside>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Quick answers</p><h2>Visa questions we get every week</h2></div>
    {faq_block([
      ("Can my wife and son both come with me?", "Usually one attendant is granted on the M-2 route, and hospitals often recommend a second for transplant or paediatric cases. Apply for what you need and attach the hospital letter; the mission decides."),
      ("My treatment will take four months. Is a one-year visa enough?", "Yes. The medical visa's default validity is now one year with multiple entries, and it can be extended at the FRRO if treatment runs longer."),
      ("Can I travel to another city or country on a medical visa?", "You can travel within India. The visa is for treatment in India; if you plan a side trip to Nepal or Sri Lanka, check the rules before you book."),
      ("Do children need their own visa?", "Yes. Each traveller needs a passport and a visa, including infants. A paediatric patient needs the M-1 or M-3 visa in their own name."),
    ])}
  </div>
</section>
{cta_band("Need the visa letter first?",
          "Accept the treatment plan and the estimate, and the hospital issues the letter. We coordinate the dates so your visa and admission line up.")}
"""
    return page("visa.html", "Medical Visa for India 2026 — Rules, Documents, Attendants | AEMEKA Hospitality",
                "India's medical visa explained: M-1 patient and M-2 attendant codes, one-year multiple-entry validity from November 2026, e-medical visa for 171 countries, documents and extensions.",
                body, "visa.html")


def wellness():
    body = f"""
{page_hero("AYUSH treatment and wellness in India",
           "Ayurveda, yoga, unani, siddha and homoeopathy have their own visa codes, their own hospitals and their own evidence base. Here is how to tell a serious programme from a spa with a doctor on call.",
           [("index.html", "Home"), ("wellness.html", "Wellness")], "Wellness")}
<section class="section">
  <div class="wrap two-col">
    <div class="article">
      <h2>What AYUSH means</h2>
      <p>AYUSH is the umbrella term for India's five traditional systems: Ayurveda, Yoga and Naturopathy, Unani, Siddha, and Homoeopathy. They are regulated by the Ministry of Ayush, taught in recognised colleges, and practised in hospitals that range from government institutes to resort-style retreats.</p>
      <p>India created a dedicated <strong>Ayush visa</strong> in July 2023, and the November 2026 overhaul added the M-3 and M-4 codes for AYUSH patients and their attendants. That gives traditional treatment the same one-year, multiple-entry terms as conventional medical visas.</p>

      <h2>What the evidence supports</h2>
      <p>Be clear-eyed about this. Yoga and physiotherapy have good evidence for chronic low-back pain, and structured yoga programmes help with stress and sleep. Ayurvedic Panchakarma has a long clinical tradition and a reasonable record for musculoskeletal complaints and recovery programmes. Some Ayurvedic preparations, however, have been linked to heavy-metal contamination, and "detox" claims for serious disease have no evidence behind them.</p>
      <div class="callout"><h4>The rule we apply</h4><p>AYUSH is a complement to medical treatment, not a substitute for it. If a programme promises to cure cancer, diabetes or kidney failure, leave. If it promises to help you recover, sleep better and move more comfortably, that is a claim it can probably keep.</p></div>

      <h2>What a serious programme looks like</h2>
      <ul>
        <li>A qualified BAMS or MD (Ayu) doctor assesses you in person, and takes a real history</li>
        <li>The centre is accredited, or attached to an NABH-accredited hospital</li>
        <li>You get a written treatment plan with a duration and a price before you start</li>
        <li>Medicines are from a licensed pharmacy, with batch numbers on the label</li>
        <li>They ask what conventional medicines you take, and warn you about interactions</li>
        <li>There is a doctor available at night, and a hospital within reach</li>
      </ul>

      <h2>Where to go</h2>
      <p>Kerala is the traditional home of Ayurveda, with the monsoon (June to August) considered the best season for Panchakarma. Coimbatore, Mysuru, Rishikesh and Uttarakhand have established yoga centres; Gujarat and Rajasthan have wellness retreats attached to heritage hotels. Prices range from $60 a day for a basic centre to $400 a day for a full retreat programme with accommodation.</p>
    </div>
    <aside class="sticky-side">
      <div class="form-card">
        <h4>Typical programmes</h4>
        <ul class="mini-list">
          <li><span class="num">7</span><span><b>7 days</b> — stress and sleep reset, daily massage and yoga</span></li>
          <li><span class="num">14</span><span><b>14 days</b> — Panchakarma, the standard therapeutic course</span></li>
          <li><span class="num">21</span><span><b>21 days</b> — musculoskeletal or post-illness recovery</span></li>
          <li><span class="num">28</span><span><b>28 days</b> — full programme, usually with a strict diet</span></li>
        </ul>
        <a class="btn btn--primary" href="contact.html" style="width:100%;margin-top:1rem">Ask about a programme</a>
      </div>
    </aside>
  </div>
</section>
{cta_band("Combining treatment and recovery",
          "A growing number of patients have surgery in Chennai or Kochi and then spend two weeks at an Ayurvedic centre before flying home. We can plan the two parts together.")}
"""
    return page("wellness.html", "AYUSH Treatment & Wellness in India — Ayush Visa Guide | AEMEKA Hospitality",
                "Ayurveda, yoga and AYUSH treatment in India: the Ayush visa and M-3 codes, what the evidence supports, how to spot a serious programme and where to go.",
                body, "wellness.html")
