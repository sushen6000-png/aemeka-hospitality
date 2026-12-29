# -*- coding: utf-8 -*-
"""Section pages 4-18: the service pages behind the company's section list.

Copy rules applied here: no invented partners, doctors, testimonials or outcome
claims; no superlatives or comparative claims (NMC advertising rules); any
commercial term that is still open is described, not committed, and the patient
is told it is confirmed before they commit.
"""
from site_data import SITE
from layout import page, table as _table, faq_block, cta_band, page_hero, icon


def table(head, rows, note=""):
    return _table(head, rows, note, highlight=None)


def _aside(title, intro, items, cta=("contact.html", "Start an enquiry"), note=""):
    li = "".join('<li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t)
                 for i, t in enumerate(items))
    n = '<p class="form-note">%s</p>' % note if note else ""
    return """
    <aside class="sticky-side">
      <div class="form-card">
        <h4>%s</h4>
        <p style="font-size:.92rem">%s</p>
        <ul class="mini-list" style="margin-top:.8rem">%s</ul>
        <a class="btn btn--primary" href="%s" style="width:100%%;margin-top:1rem">%s</a>
        %s
      </div>
    </aside>""" % (title, intro, li, cta[0], cta[1], n)


def _open(term, detail):
    """A neutral note where a commercial term is not yet fixed."""
    return ('<div class="callout"><h4>What is confirmed before you commit</h4>'
            '<p>%s</p></div>' % detail)


# ---------------------------------------------------------------- 4 medical travel
def medical_travel():
    stages = [
        ["Records", "Reports, imaging, biopsy, medication list and a short history reach a specialist.", "Day 0"],
        ["Written opinion", "A named surgeon confirms the diagnosis, the operation and the alternatives.", "1–3 days"],
        ["Estimate", "Line by line, with the exclusions named, in your currency.", "3–7 days"],
        ["Visa", "Hospital invitation letter, then the medical and attendant visa.", "1–2 weeks"],
        ["Travel and stay", "Flights timed to the admission date, accommodation near the hospital, transfers.", "2–4 weeks"],
        ["Treatment", "Admission, surgery or therapy, ward or ICU, physiotherapy.", "As scheduled"],
        ["Return and follow-up", "Discharge papers in English, a review before you fly, a teleconsult after.", "Ongoing"],
    ]
    body = f"""
{page_hero("Medical travel to India, arranged around the treatment",
           "Travelling for an operation is a project with a medical core: records, an opinion, an estimate, a visa, a flight, a bed for a month, and a doctor at home who needs the paperwork afterwards. This page is how we sequence it.",
           [("index.html", "Home"), ("medical-travel.html", "Medical travel")], "Medical travel")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>What medical travel actually involves</h2>
      <p>Most patients who travel for treatment are not choosing between hospitals on price alone. They are managing a diagnosis, a family, a passport and a job at the same time, in a country they may never have visited. The hospital treats the condition. Everything around it is what decides whether the trip works.</p>
      <p>We organise that surrounding work: collecting the records a specialist needs, getting a written opinion and a line-by-line estimate, the visa letter and application, flights and a place to stay near the hospital, transfers, an interpreter, and the handover to your own doctor when you get home.</p>
      <h2>Who does what</h2>
      {table(["We handle", "The hospital handles", "Only you can do"], [
        ["Records, translation, opinion routing", "Diagnosis and treatment decisions", "Decide whether to travel at all"],
        ["Cost estimate and its exclusions", "The clinical team, theatre and ward", "Sign the consent forms"],
        ["Visa letter and application support", "Medical visa documentation", "Attend the visa appointment if required"],
        ["Flights, accommodation, transfers", "Admission and discharge dates", "Arrange your companion and funds"],
        ["Interpreter and case management", "Discharge summary and imaging", "Continue treatment and physiotherapy at home"],
      ], "A hospital will not accept a patient whose records have not been reviewed by its own clinicians. That review is the gate, and it comes before any booking.")}
      <h2>The sequence, with realistic timings</h2>
      {table(["Stage", "What happens", "Typical time"], stages, "Timings assume a routine case. Oncology and transplant cases take longer: staging, donor workup and committee approval come first.")}
      <div class="callout callout--teal"><h4>What we do not do</h4><p>We are not a hospital and we do not give medical advice. We do not choose your treatment, and we do not promise an outcome. The clinical decisions belong to the hospital's doctors and to you.</p></div>
    </div>
    {_aside("Start with your records", "Send what you have. A phone photo of a printed report is enough for a first review.", ["Reports and imaging", "Current medication", "A short history", "Your questions"])}
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Start here</p><h2>The five pages patients use most</h2></div>
    <div class="grid grid--3">
      <a class="card" href="treatments.html"><div class="icon">{icon('heart')}</div><h3>Treatments</h3><p>Twenty-two procedures with indicative costs, hospital stays and the questions that decide the outcome.</p><span class="card-link">Read more</span></a>
      <a class="card" href="costs.html"><div class="icon">{icon('wallet')}</div><h3>What it costs</h3><p>Package ranges, what is included and excluded, and the trip costs patients forget.</p><span class="card-link">Read more</span></a>
      <a class="card" href="destinations.html"><div class="icon">{icon('globe')}</div><h3>Cities</h3><p>Eight hubs compared on specialty, flights, climate and what a recovery stay is like.</p><span class="card-link">Read more</span></a>
      <a class="card" href="process.html"><div class="icon">{icon('clipboard')}</div><h3>The journey</h3><p>From first message to follow-up at home, with documents and timings.</p><span class="card-link">Read more</span></a>
      <a class="card" href="visa.html"><div class="icon">{icon('doc')}</div><h3>Medical visa</h3><p>M-1 to M-4, one-year multiple entry, attendants and extensions.</p><span class="card-link">Read more</span></a>
      <a class="card" href="hospitals.html"><div class="icon">{icon('shield')}</div><h3>Hospitals</h3><p>Accreditation, how to verify it, and the ten questions to ask.</p><span class="card-link">Read more</span></a>
    </div>
  </div>
</section>
{cta_band()}
"""
    return page("medical-travel.html", "Medical Travel to India — How the Journey Is Arranged | AEMEKA Hospitality",
                "What medical travel to India involves: records, a written specialist opinion, a line-by-line estimate, the medical visa, flights, accommodation and the handover to your doctor at home.",
                body, "medical-travel.html")


# ---------------------------------------------------------------- 5 accommodation
def accommodation():
    rows = [
        ["Hospital guest house", "Inside or beside the hospital", "Short stays, early admissions", "Basic; book through the hospital"],
        ["Serviced apartment", "1–3 km from the hospital", "Two weeks or more, with family", "Kitchen, laundry, space for a companion"],
        ["Hotel with medical rates", "City centre or hospital district", "Shorter stays, visiting family", "Room service, accessible rooms on request"],
        ["Family or friend stay", "Wherever you have support", "Long recoveries, if the commute is short", "Cheapest, but check the distance to the hospital"],
    ]
    body = f"""
{page_hero("Accommodation for a treatment stay",
           "A medical stay is not a holiday booking. It is usually longer, it involves a companion, the dates move with the surgeon's list, and the address matters more than the view.",
           [("index.html", "Home"), ("accommodation.html", "Accommodation")], "Accommodation")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>What makes a medical stay different</h2>
      <ul class="list-check">
        <li><strong>Length.</strong> Two weeks for a joint replacement, a month for cardiac surgery, three months for a transplant. Nightly hotel rates become a monthly budget.</li>
        <li><strong>A companion.</strong> Most patients travel with one family member, and most hospitals allow one attendant in the room. The rest need somewhere to sleep.</li>
        <li><strong>Dates that move.</strong> Discharge depends on recovery. A booking that cannot be extended is a booking that will cost you.</li>
        <li><strong>Distance.</strong> A 6 km drive in Delhi or Mumbai can take 40 minutes. Choose the address by minutes to the hospital, not by kilometres.</li>
        <li><strong>Access.</strong> Lifts, wide doors, a shower you can step into, and a kitchen if the diet is restricted.</li>
      </ul>
      <h2>Four kinds of stay</h2>
      {table(["Type", "Where", "Best for", "What to check"], rows, "Rates and availability change by city and season. We confirm both, in writing, before anything is booked.")}
      <h2>What we ask before recommending a place</h2>
      <p>Admission date and expected length of stay, how many people are travelling, whether a wheelchair or a walker will be used, dietary restrictions, the hospital's visiting hours, and whether you would rather be beside the hospital or in a part of the city you know.</p>
      {_open("accommodation", "Whether we reserve the room and you pay the property, or we book and settle with the property and bill you once, depends on the agreement with that property. Your case manager confirms the rate, the cancellation terms and who you pay before you commit, and nothing is booked without your confirmation.")}
      <div class="callout callout--teal"><h4>If the dates move</h4><p>Tell your case manager as soon as the surgeon changes the discharge date. Extending a stay is easy when it is done a day ahead and expensive when it is done at the desk.</p></div>
    </div>
    {_aside("Ask about a stay", "Tell us the city, the hospital and the dates you expect. We come back with options near the hospital and what each costs per week.", ["City and hospital", "Admission date", "How many people", "Mobility or diet needs"], ("contact.html", "Ask about accommodation"))}
  </div>
</section>
{cta_band("Coming for treatment and need a place to stay?",
          "Send the city, the hospital and the expected dates. We will come back with options by the week, not by the night, and the terms in writing.")}
"""
    return page("accommodation.html", "Accommodation for Medical Stays in India | AEMEKA Hospitality",
                "Where to stay during treatment in India: hospital guest houses, serviced apartments and hotels near partner hospitals, what to check, and how dates that move are handled.",
                body, "accommodation.html")


# ---------------------------------------------------------------- 6 second opinion
def second_opinion():
    body = f"""
{page_hero("A second medical opinion, before you buy a ticket",
           "An operation is a decision, not an itinerary. A written opinion from a specialist who has read your records tells you whether the operation you have been advised is the right one, and what it would cost in India.",
           [("index.html", "Home"), ("second-opinion.html", "Second opinion")], "Second opinion")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>When a second opinion is worth it</h2>
      <ul class="list-check">
        <li>A surgeon has advised an operation and you want to know whether there is a non-surgical option.</li>
        <li>The diagnosis is serious and the treatment plan is complex: cancer, cardiac surgery, spine, transplant.</li>
        <li>You have been told the procedure is not available, or not affordable, where you live.</li>
        <li>Two doctors at home have said different things.</li>
      </ul>
      <h2>What to send</h2>
      <p>Recent imaging reports (the report matters more than the films, though the films help), biopsy or histopathology, blood work, a discharge summary if you have been in hospital, the medication list, and a short note of what you have been told and by whom. Photographs of printed reports are acceptable.</p>
      <h2>What you get back</h2>
      <ul class="list-check">
        <li>The specialist's reading of the diagnosis, and whether they agree with it</li>
        <li>The options, including doing nothing and doing less</li>
        <li>The operation they would advise, and why</li>
        <li>The risks and the recovery, in plain language</li>
        <li>An indicative cost range and an expected length of stay in India</li>
      </ul>
      {_open("second opinion", "Whether a review carries a fee, and how it is credited if you travel, is set per case and confirmed to you before the review begins. You will never be asked to pay a person, and no payment is taken before you agree to the terms in writing.")}
      <div class="callout"><h4>What an opinion is not</h4><p>It is not a diagnosis. No responsible doctor diagnoses from records alone. The opinion tells you whether travelling is worth considering and what the hospital would plan; the examination on arrival is what confirms it.</p></div>
      <h2>How long it takes</h2>
      <p>Routine cases come back in two to three working days. Oncology and transplant cases take longer because the records are reviewed by a board rather than one doctor.</p>
    </div>
    {_aside("Request a review", "Send the reports you have. If something is missing we will tell you exactly what to add.", ["Imaging reports", "Biopsy or blood work", "Medication list", "Your question"], ("contact.html", "Request a second opinion"), "No obligation to travel.")}
  </div>
</section>
<section class="section section--sand">
  <div class="wrap narrow">
    <div class="section-head"><p class="eyebrow">Questions</p><h2>About second opinions</h2></div>
    {faq_block([
      ("Will the specialist know who I am?", "Only what you put in the file. We send your records, not your contact details, unless you ask us to introduce you."),
      ("Can I choose the hospital or the doctor?", "You can ask. We route to a specialist who treats your condition regularly; if you name a hospital, we tell you honestly whether it is the right place for your case."),
      ("What if the second opinion disagrees with my doctor at home?", "That happens, and it is useful. We send you the reasoning, not just the conclusion, so your own doctor can respond to it."),
      ("Do I have to travel if I ask for an opinion?", "No. Many patients take the opinion and stay home, or use it to plan treatment later."),
    ])}
  </div>
</section>
{cta_band()}
"""
    return page("second-opinion.html", "Second Medical Opinion for Treatment in India | AEMEKA Hospitality",
                "How to get a written second opinion from a specialist in India before you travel: what to send, what you receive back, how long it takes and what an opinion is not.",
                body, "second-opinion.html")


# ---------------------------------------------------------------- 7 online consultation
def online_consultation():
    body = f"""
{page_hero("Online consultation",
           "A scheduled video conversation with the doctor who would treat you, before you travel, or with your treating doctor after you go home.",
           [("index.html", "Home"), ("online-consultation.html", "Online consultation")], "Consultation")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>What a consultation is used for</h2>
      <ul class="list-check">
        <li>Discussing a written opinion before committing to travel</li>
        <li>Answering the questions a report cannot: recovery, pain, time off work, what to expect on arrival</li>
        <li>The post-discharge review at two to six weeks, with your own doctor in the room if you wish</li>
        <li>Reviewing a wound, a scan or a blood result when you are already home</li>
      </ul>
      <h2>What it is not</h2>
      <p>It is not an emergency service and it is not a first diagnosis. If you have chest pain, breathlessness, bleeding, sudden weakness or a high fever, contact your local emergency service. A video call cannot examine you.</p>
      <h2>How a consultation runs</h2>
      {table(["Step", "What happens"], [
        ["1. Request", "You ask for a consultation and name the doctor or the specialty."],
        ["2. Documents", "We collect the records and any imaging the doctor needs, and send them ahead."],
        ["3. Scheduling", "A time is fixed in your time zone, with the interpreter if you need one."],
        ["4. The call", "A video conversation, usually 20 to 30 minutes, with your questions in advance."],
        ["5. Written summary", "You receive a short note of what was discussed and what happens next."],
      ], "The doctor decides what can and cannot be assessed remotely. If they think you need to be examined, they will say so.")}
      {_open("consultation", "Who provides the consultation, on which platform, and whether it carries a fee are confirmed with you when the appointment is offered. Nothing is charged before you agree to the appointment and its terms.")}
      <div class="callout callout--teal"><h4>Practical</h4><p>You need a stable connection, a quiet room, your medication list in front of you, and a list of questions written down. Bring a family member if you want a second set of ears.</p></div>
    </div>
    {_aside("Request a consultation", "Tell us the specialty, the doctor if you have one in mind, and two or three times that suit you.", ["Specialty or doctor", "Your records", "Time zone", "Interpreter needed?"], ("contact.html", "Request a consultation"))}
  </div>
</section>
{cta_band("Questions before you travel?",
          "A consultation is often the cheapest way to find out whether travelling makes sense at all. Ask for one and put your questions in advance.")}
"""
    return page("online-consultation.html", "Online Consultation with a Specialist in India | AEMEKA Hospitality",
                "How online consultations work for international patients: what they are used for, what they are not, the steps from request to written summary, and what to prepare.",
                body, "online-consultation.html")


# ---------------------------------------------------------------- 8 medical records
def medical_records():
    body = f"""
{page_hero("Medical records: how they are handled",
           "Records are the most sensitive thing a patient sends us. This page explains what we collect, who sees it, how it travels, and what the patient portal will do when it is live.",
           [("index.html", "Home"), ("medical-records.html", "Medical records")], "Records")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <div class="callout"><h4>Status, stated plainly</h4><p>The patient portal is in build, not live. Today, records travel by email or a secure transfer link, and the sections below describe how they are handled now. When the portal is live, this page will change to describe it, with the date.</p></div>
      <h2>What we collect</h2>
      <p>Only what a specialist needs to give an opinion: imaging reports and images, biopsy and histopathology, blood work, discharge summaries, the medication list, allergies, and the clinical question you want answered.</p>
      <h2>Why we hold it</h2>
      <p>To obtain the opinion, the estimate and the visa letter, and to coordinate treatment if you travel. Nothing else. We do not sell records, and we do not share them with advertisers or with any hospital you have not agreed to.</p>
      <h2>Who sees it</h2>
      <ul class="list-check">
        <li>The hospital or specialist we approach for the opinion, once you have agreed which one</li>
        <li>Your named case manager, and the clinical staff involved in your case</li>
        <li>Nobody else, unless you ask us in writing to share it with someone, such as your own doctor at home</li>
      </ul>
      <h2>How it is kept</h2>
      <p>Records are held in a private store with access limited to the case team, not on a public link, and not in an open chat group. Access is logged. Files are kept for the period your case and follow-up require, then deleted on request or on the schedule set out in our privacy policy.</p>
      <h2>What the portal will do</h2>
      <p>When it ships, the patient portal will let you upload records yourself, see exactly which hospital has received them, download your discharge summary and imaging, and withdraw consent. Partners will see only the documents relevant to their part of the case, and every view will be logged.</p>
      <h2>What you should do</h2>
      <ul class="list-check">
        <li>Send the minimum needed, not your entire medical history</li>
        <li>Ask us to delete the file when your case closes, if you would rather not have it held</li>
        <li>Keep your own copy of every report, scan and discharge summary</li>
        <li>Do not send payment details, passwords or identity documents unless we specifically ask for a visa application</li>
      </ul>
      <div class="callout callout--teal"><h4>Email is not a vault</h4><p>An ordinary email is not encrypted end to end. If you would rather not send records by email, ask your case manager for a secure transfer link before you send anything.</p></div>
    </div>
    {_aside("Send records securely", "Tell us what you need reviewed and we will send a secure upload link rather than an email address.", ["Ask for a secure link", "Send the minimum", "Confirm who receives it", "Set a deletion date"], ("contact.html", "Ask for a secure link"))}
  </div>
</section>
{cta_band("Need your records reviewed?",
          "Ask for a secure upload link. We will tell you exactly which documents the specialist needs before you send anything.")}
"""
    return page("medical-records.html", "Medical Records — How They Are Handled | AEMEKA Hospitality",
                "How medical records are collected, stored, shared and deleted when you enquire about treatment in India, what the patient portal will do, and how to send records securely.",
                body, "medical-records.html")


# ---------------------------------------------------------------- 9 airport transport
def airport_transport():
    rows = [
        ["Airport arrival", "Meet and assist inside the terminal, then a transfer to the hospital or the accommodation", "Flight number, arrival time, number of bags"],
        ["Hospital visits", "Daily or on-demand transfers between the accommodation and the hospital", "Appointment times"],
        ["Discharge", "A vehicle that fits a patient who cannot sit upright for long, with space for a companion", "Discharge date and mobility"],
        ["Departure", "Transfer to the airport with time for wheelchair assistance and check-in", "Airline medical clearance if needed"],
      ]
    body = f"""
{page_hero("Airport pickup and transport",
           "The first hour after a long flight decides how the rest of the trip feels. Someone at the gate, a vehicle that fits the luggage and the mobility, and a driver who knows which entrance of the hospital you need.",
           [("index.html", "Home"), ("airport-transport.html", "Airport pickup")], "Transport")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>What we arrange</h2>
      {table(["Journey", "What it includes", "What we need from you"], rows, "Vehicle type is matched to mobility: sedan, SUV, wheelchair-accessible van, or a stretcher ambulance when the hospital requires it.")}
      <h2>Arriving</h2>
      <p>Send the flight number and the arrival time, not the departure time. If the flight is delayed, the pickup moves with it. For patients arriving on a stretcher or with oxygen, the airline needs medical clearance before departure, and the hospital needs notice before arrival; both take days, not hours, so tell us early.</p>
      <h2>Between the hospital and where you are staying</h2>
      <p>For a two-week stay, daily transfers are usually cheaper as a package than as single rides, and much easier than finding a taxi after a physiotherapy session. Tell your case manager the appointment schedule once the hospital gives it to you.</p>
      {_open("transport", "Whether transfers are included in your arrangement or billed separately is confirmed in your estimate, with the rate per journey. You will know the cost before you land, and you will never be asked to pay a driver in cash without a receipt.")}
      <div class="callout callout--teal"><h4>One thing to know</h4><p>Traffic in Delhi, Mumbai and Bengaluru is unpredictable. For an appointment at 9 am, leave at 7.30, not at 8.15. Your driver will tell you honestly what time to leave.</p></div>
    </div>
    {_aside("Book a pickup", "Send the flight details and the hospital address. We confirm the vehicle, the driver and the meeting point.", ["Flight number", "Arrival date and time", "Hospital or address", "Mobility needs"], ("contact.html", "Book a pickup"))}
  </div>
</section>
{cta_band()}
"""
    return page("airport-transport.html", "Airport Pickup and Transport for Patients | AEMEKA Hospitality",
                "Airport meet and assist, hospital transfers and discharge transport for international patients in India, including wheelchair vans and stretcher ambulances.",
                body, "airport-transport.html")


# ---------------------------------------------------------------- 10 insurance
def insurance():
    body = f"""
{page_hero("Travel and medical insurance",
           "Most international health policies do not pay an Indian hospital directly. They reimburse you afterwards. That single fact decides how you should plan the money for a trip.",
           [("index.html", "Home"), ("insurance.html", "Insurance")], "Insurance")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>Direct billing or reimbursement</h2>
      <p>Direct billing means the insurer pays the hospital and you pay the excess. It is common in the Gulf and rare elsewhere. Reimbursement means you pay the hospital in full and claim afterwards, which means you need the money available before you travel, and the paperwork must be complete or the claim is refused.</p>
      <h2>What to check before you travel</h2>
      <ul class="list-check">
        <li>Whether treatment abroad is covered at all, and whether it needs pre-authorisation before you fly</li>
        <li>Whether the condition you are travelling for counts as pre-existing, and what the waiting period is</li>
        <li>What documents the insurer requires: itemised invoices, discharge summary, operative notes, original receipts</li>
        <li>Whether repatriation and complications are covered, not only the planned procedure</li>
        <li>The claim deadline after the treatment date</li>
      </ul>
      <h2>What we do, and what we do not</h2>
      <p>We help you assemble a complete claim file: itemised hospital invoices, the discharge summary, the operative notes and the payment receipts, in English. We do not sell insurance, we do not advise on which policy to buy, and we are not an insurer, a broker or an agent. Insurance is a regulated activity in India, and recommending a policy is not something we take on.</p>
      {_open("insurance", "If you already hold a policy, send us the pre-authorisation form and we will tell you which documents the hospital can issue and when. Your insurer decides the claim, not us, and not the hospital.")}
      <div class="callout"><h4>Travel insurance is not optional</h4><p>Buy a policy that covers medical complications and repatriation, and declare the treatment you are travelling for. An undeclared pre-existing condition is the most common reason a claim is refused.</p></div>
      <h2>If you have no insurance</h2>
      <p>Then the estimate is the plan: know the cost before you travel, keep a reserve of 15 to 25 per cent for the unexpected, and pay the hospital directly. See the <a href="costs.html">cost guide</a> for what the trip around the operation adds.</p>
    </div>
    {_aside("Ask about a claim file", "Tell us which insurer and which policy. We will tell you what the hospital can issue and what to collect as you go.", ["Insurer and policy", "Pre-authorisation", "Documents needed", "Deadline"], ("contact.html", "Ask about insurance documents"))}
  </div>
</section>
{cta_band("Treatment booked and an insurer to satisfy?",
          "Send the policy and the pre-authorisation form. We will line up the documents the hospital must issue before you are discharged.")}
"""
    return page("insurance.html", "Travel and Medical Insurance for Treatment in India | AEMEKA Hospitality",
                "How insurance works for treatment in India: direct billing versus reimbursement, pre-authorisation, the documents a claim needs, and why we do not sell or advise on policies.",
                body, "insurance.html")


# ---------------------------------------------------------------- 12 patient support
def patient_support():
    body = f"""
{page_hero("Patient support",
           "One named person who knows your case, answers your messages, and is in the room when something needs chasing.",
           [("index.html", "Home"), ("patient-support.html", "Patient support")], "Support")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>What a case manager does</h2>
      <ul class="list-check">
        <li>Collects the records and sends them to the right specialist</li>
        <li>Chases the opinion and the estimate, and explains what is in them</li>
        <li>Coordinates the visa letter and the admission date</li>
        <li>Books the flight, the stay and the transfers against that date</li>
        <li>Sits between you and the hospital's international office when something is unclear</li>
        <li>Makes sure the discharge papers and imaging leave with you</li>
      </ul>
      <h2>How to reach us</h2>
      <p>You get a direct number and an email address for your case manager, and the hours they cover. Outside those hours, the hospital's own clinical team is the right contact for anything medical; your case manager is for coordination.</p>
      <div class="callout"><h4>Medical questions go to the doctors</h4><p>We do not answer clinical questions, and we do not pass on advice the treating team has not given. If you are worried about a symptom, contact the hospital team or your local doctor. In an emergency, call your local emergency number.</p></div>
      <h2>Languages</h2>
      <p>Cases are handled in English and Hindi. Where a patient would rather speak another language, an interpreter is arranged for consultations and for the hospital stay, and the choice is confirmed before you travel.</p>
      <h2>What we ask of you</h2>
      <ul class="list-check">
        <li>Send the reports once, complete, rather than in pieces over a week</li>
        <li>Tell us early if the dates change, at either end of the trip</li>
        <li>Keep your own copy of every document</li>
        <li>Tell us if you are unhappy about something while it can still be fixed</li>
      </ul>
      <h2>If something goes wrong</h2>
      <p>Raise it with your case manager first, in writing. If it is clinical, it goes to the hospital's patient-relations office, and the hospital's own complaint process applies. If it is ours, it is answered by the person who owns the relationship with that hospital, not by a call centre.</p>
    </div>
    {_aside("Talk to a case manager", "Tell us the treatment and the city. We will tell you who would handle your case and how to reach them.", ["Your case", "Your city", "Your dates", "Your language"], ("contact.html", "Ask for a case manager"))}
  </div>
</section>
{cta_band()}
"""
    return page("patient-support.html", "Patient Support and Case Management | AEMEKA Hospitality",
                "How AEMEKA Hospitality supports international patients: a named case manager, what they handle, how to reach them, languages, and what to do if something goes wrong.",
                body, "patient-support.html")


# ---------------------------------------------------------------- 13 corporate
def corporate():
    body = f"""
{page_hero("Corporate healthcare",
           "For employers, insurers and associations whose people travel for treatment, or who send patients to India.",
           [("index.html", "Home"), ("corporate-healthcare.html", "Corporate")], "Corporate")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>Three ways organisations use us</h2>
      <div class="grid grid--3" style="margin-bottom:1.6rem">
        <div class="card"><div class="icon">{icon('globe')}</div><h3>Employer referrals</h3><p>An employee needs treatment that is unavailable, unaffordable or slow at home. The employer wants it handled, documented and reported, without becoming the medical decision-maker.</p></div>
        <div class="card"><div class="icon">{icon('shield')}</div><h3>Insurer partnerships</h3><p>An insurer or third-party administrator needs a partner in India who can receive a case, coordinate the hospital and return the documents a claim requires.</p></div>
        <div class="card"><div class="icon">{icon('chat')}</div><h3>Association and embassy channels</h3><p>A defined community in a source market needs a route into accredited Indian hospitals with someone accountable for the coordination.</p></div>
      </div>
      <h2>What an arrangement covers</h2>
      <ul class="list-check">
        <li>A named account contact and an escalation route</li>
        <li>Case intake with a defined document set and response time</li>
        <li>Written estimates before any commitment</li>
        <li>Monthly reporting: cases opened, treated, pending, and where they stopped</li>
        <li>Confidentiality terms that match your own obligations</li>
      </ul>
      {_open("corporate", "Fees, volume commitments and reporting are set in the agreement. Nothing in this page is an offer, and no arrangement starts without a signed contract and a defined pilot.")}
      <div class="callout callout--teal"><h4>Medical decisions stay clinical</h4><p>We do not decide who is fit to travel or what treatment is appropriate. Those decisions belong to the treating doctors, and the employer's role is limited to what it authorises and pays for.</p></div>
    </div>
    {_aside("Corporate enquiry", "Tell us the size and location of your population, and what you are trying to solve. We will reply with the model that fits and the documents we would need.", ["Organisation and country", "Who you send", "What you need", "Timeline"], ("contact.html", "Make a corporate enquiry"))}
  </div>
</section>
{cta_band()}
"""
    return page("corporate-healthcare.html", "Corporate Healthcare and Insurer Partnerships | AEMEKA Hospitality",
                "How employers, insurers and associations use AEMEKA Hospitality for treatment travel to India: employer referrals, insurer partnerships, reporting and confidentiality.",
                body, "corporate-healthcare.html")


# ---------------------------------------------------------------- 15 become an agent
def become_an_agent():
    body = f"""
{page_hero("Become an agent",
           "Clinics, facilitators and insurers in source markets refer patients to India. An agent agreement makes that referral traceable, documented and paid on terms both sides can audit.",
           [("index.html", "Home"), ("become-an-agent.html", "Become an agent")], "Agents")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>Who this is for</h2>
      <ul class="list-check">
        <li>Clinics and diagnostic centres in source markets that see patients who need treatment abroad</li>
        <li>Medical travel facilitators with a defined territory</li>
        <li>Insurers and third-party administrators with members who travel</li>
        <li>Community organisations and diaspora associations</li>
      </ul>
      <p>Agents are appointed in source markets only. AEMEKA does not appoint agents inside India, and no Indian hospital, clinic or doctor is paid per patient referred to us.</p>
      <h2>How it works</h2>
      {table(["Step", "What happens"], [
        ["1. Apply", "Tell us your market, the patients you see and how you would refer them."],
        ["2. Verify", "We complete know-your-agent checks: identity, registration where relevant, and references."],
        ["3. Agreement", "Territory, referral process, data handling and the agent's fee, in writing."],
        ["4. Refer", "Cases are submitted with the documents attached, and tracked in one place."],
        ["5. Settle", "The agent's fee is calculated from settled cases and paid on the agreed cycle."],
      ], "No agent is appointed without a signed agreement and completed checks.")}
      {_open("agent", "Fee rates, payment cycles and territory are set in the agreement, not on this page. Ask for the current terms and you will get them in writing before you refer anyone.")}
      <h2>Rules we do not bend</h2>
      <ul class="list-check">
        <li>No agent collects cash from a patient for treatment. Money goes to the hospital, against a hospital receipt.</li>
        <li>No Indian hospital, clinic or doctor is paid per patient referred. An agent's fee is paid by AEMEKA for preparing and supporting a case, in the agent's own market.</li>
        <li>No referral involving a paid or unrelated organ donor. Commercial organ sale is a criminal offence in India.</li>
        <li>No patient details shared without the patient's documented consent.</li>
        <li>No poaching: a patient you refer stays with you for that case.</li>
        <li>No claims about outcomes, and no promises about visa approval.</li>
      </ul>
      <div class="callout"><h4>Why the rules are strict</h4><p>India's medical travel sector is only partly regulated, and intermediaries are the weakest link. An agent network is only worth building if it can be audited, and these five rules are what make that possible.</p></div>
    </div>
    {_aside("Apply to become an agent", "Tell us your market and how you work. We reply with the checks we run and the agreement outline.", ["Your market", "Your organisation", "How you refer", "References"], ("contact.html", "Apply as an agent"))}
  </div>
</section>
{cta_band()}
"""
    return page("become-an-agent.html", "Become an Agent — Referral Partnerships | AEMEKA Hospitality",
                "Agent and referral agreements with AEMEKA Hospitality: source-market agents only, the verification and agreement process, how the agent's fee is settled, and the rules we do not bend.",
                body, "become-an-agent.html")


# ---------------------------------------------------------------- 17 blog
def blog():
    body = f"""
{page_hero("Health blog and resources",
           "Plain guides on treatment in India: what it costs, how the visa works, how to check a hospital, and what recovery actually looks like. Written for patients, not for search engines.",
           [("index.html", "Home"), ("blog.html", "Blog")], "Resources")}
<section class="section">
  <div class="wrap two-col two-col--wide">
    <div class="article">
      <h2>Start with these</h2>
      <p>The resources that already exist on this site, in the order patients usually need them.</p>
      <div class="grid grid--2" style="margin-bottom:1.6rem">
        <a class="card" href="costs.html"><h3>What treatment costs</h3><p>Package ranges for 22 procedures, what is included and excluded, and the trip costs patients forget.</p><span class="card-link">Read</span></a>
        <a class="card" href="visa.html"><h3>The medical visa</h3><p>M-1 to M-4, the one-year multiple-entry rule, attendant visas and extensions.</p><span class="card-link">Read</span></a>
        <a class="card" href="hospitals.html"><h3>Choosing a hospital</h3><p>What NABH and JCI accreditation do and do not prove, and ten questions to ask.</p><span class="card-link">Read</span></a>
        <a class="card" href="process.html"><h3>The journey</h3><p>From the first message to the follow-up call at home, with the documents you need.</p><span class="card-link">Read</span></a>
      </div>
      <h2>What will be published here</h2>
      <ul class="list-check">
        <li>Visa rejections: the five reasons they happen and how to avoid each</li>
        <li>Travelling with an attendant: documents, money, and what the hospital allows</li>
        <li>Aftercare at home: the questions to ask before you leave India</li>
        <li>How to spot a fake facilitator: the checks that take five minutes</li>
        <li>Recovery diaries written by patients, with their written consent</li>
        <li>Cost explainers by procedure, updated when the underlying data changes</li>
      </ul>
      <h2>How we publish</h2>
      <p>Health writing is read by people making frightening decisions, so the rules are simple: every clinical article is reviewed by a qualified doctor before it goes up; every price and rule carries the date it was checked; patient stories are published only with written consent; and we do not publish claims about outcomes, or comparisons designed to make one hospital look better than another.</p>
      <div class="callout callout--teal"><h4>Nothing here is medical advice</h4><p>Articles are general information. They do not replace a consultation, and they cannot tell you what is right for your case.</p></div>
    </div>
    {_aside("Suggest a topic", "If there is a question you cannot find an answer to, tell us. The list above is built from what patients actually ask.", ["Your question", "Where you are writing from", "What you have already read"], ("contact.html", "Suggest a topic"))}
  </div>
</section>
{cta_band()}
"""
    return page("blog.html", "Health Blog and Resources for Medical Travel | AEMEKA Hospitality",
                "Guides for patients travelling to India for treatment: costs, the medical visa, choosing a hospital, aftercare, and how this site's health content is reviewed and published.",
                body, "blog.html")
