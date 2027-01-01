# -*- coding: utf-8 -*-
"""Content data for the AEMEKA Hospitality site.

Every figure that is not self-evident carries the source it came from.
Cost ranges are indicative package ranges published by an Indian MVT
facilitator (India Care Bridge, 2026) and are labelled as such on the site.
"""

SITE = {
    "name": "AEMEKA Hospitality",
    "tagline": "Global healthcare management",
    # No domain is owned. Leave this empty: the footer prints the email alone.
    # Do not put aemeka.com here (registered by someone else and parked for sale)
    # or the github.io address (canonical tags already use base_url below).
    "domain": "",
    "base_url": "sushen6000-png.github.io/aemeka-hospitality",
    # The operator's own address, used until a domain mailbox is approved.
    "email": "sushen6000@gmail.com",
    # No business phone number has been approved for the site. Leave these empty
    # and the phone line is omitted; fill them in and it appears again.
    "phone_display": "",
    "phone_href": "",
    "whatsapp": "",
    "year": "2026",
}

# ---------------------------------------------------------------- treatments
# india / us / uk are indicative package ranges in USD, from a published
# 2026 comparison table (India Care Bridge). "poa" = price on application.
TREATMENTS = [
    {
        "slug": "coronary-bypass",
        "name": "Coronary Artery Bypass (CABG)",
        "cat": "Cardiac",
        "short": "Open-heart bypass surgery with ICU care, at a fraction of Western hospital bills.",
        "india": "5,300 – 8,700", "us": "70,000 – 200,000", "uk": "25,000 – 45,000",
        "hosp": "8 days", "stay": "18–21 days",
        "intro": [
            "Coronary artery bypass grafting reroutes blood around blocked arteries using a vessel taken from the chest, arm or leg. It is still the gold standard for multi-vessel disease and for patients whose anatomy rules out stenting.",
            "Indian cardiac programmes run high volumes: a busy centre may perform several bypass operations a day, and surgeons who trained and practised in the UK, US or Australia lead many of them. What changes between hospitals is not the operation itself but the intensive-care ratio, the graft material policy and how complications are priced.",
        ],
        "includes": ["Surgeon and anaesthesia fees", "ICU and ward stay as listed", "Standard consumables and implants (confirm type)", "Pre-operative workup", "Post-operative review before departure"],
        "suited": ["Multi-vessel or left-main coronary disease", "Diabetic patients with diffuse disease", "Patients facing a long wait at home"],
        "note": "Ask which grafts are planned and whether the package covers a re-exploration or extended ICU stay.",
    },
    {
        "slug": "heart-valve",
        "name": "Heart Valve Replacement",
        "cat": "Cardiac",
        "short": "Mechanical or tissue valve replacement, including minimally invasive approaches.",
        "india": "6,800 – 11,250", "us": "80,000 – 200,000", "uk": "30,000 – 50,000",
        "hosp": "9 days", "stay": "21 days",
        "intro": [
            "Valve replacement swaps a narrowed or leaking valve for a mechanical or tissue prosthesis. The choice between the two drives everything that follows: mechanical valves need lifelong blood thinners, tissue valves may need a second operation after 10–15 years.",
            "The implant is the single biggest cost variable, and it is where package quotes differ most. A quote that names the valve model and the manufacturer is worth far more than one that does not.",
        ],
        "includes": ["Cardiac surgeon and perfusion team", "Valve prosthesis (confirm brand and type)", "ICU and ward stay", "Echocardiography before discharge"],
        "suited": ["Severe aortic or mitral stenosis", "Regurgitation with symptoms", "Patients who need surgery within weeks, not months"],
        "note": "Confirm the valve brand, whether it is included, and the anticoagulation plan you will follow at home.",
    },
    {
        "slug": "angioplasty",
        "name": "Angioplasty & Stenting",
        "cat": "Cardiac",
        "short": "Percutaneous coronary intervention with drug-eluting stents.",
        "india": "2,750 – 4,400", "us": "25,000 – 50,000", "uk": "9,000 – 15,000",
        "hosp": "3 days", "stay": "8–10 days",
        "intro": [
            "Angioplasty opens a narrowed coronary artery with a balloon and holds it open with a stent. Most patients are walking the same day and discharged within 48 hours.",
            "Because the procedure is short, it is one of the easiest treatments to combine with a short trip. It is also the one where follow-up matters most: dual antiplatelet therapy has to continue for months after you fly home.",
        ],
        "includes": ["Interventional cardiologist fees", "Drug-eluting stent (confirm number and brand)", "Cath-lab charges", "One night of monitored care"],
        "suited": ["Single or two-vessel disease", "Stable angina with suitable anatomy", "Patients who cannot take time off for open surgery"],
        "note": "Stent count and brand drive the bill. Get both written into the estimate.",
    },
    {
        "slug": "knee-replacement",
        "name": "Robotic Total Knee Replacement",
        "cat": "Orthopaedics",
        "short": "Robotic-assisted knee replacement with a structured physiotherapy programme.",
        "india": "4,300 – 7,300", "us": "35,000 – 60,000", "uk": "15,000 – 22,000",
        "hosp": "4 days", "stay": "14 days",
        "intro": [
            "Knee replacement resurfaces the worn ends of the joint with metal and plastic components. Robotic assistance helps the surgeon place the implant within a planned alignment, which matters most in deformed or previously operated knees.",
            "The operation is only half the recovery. The other half is physiotherapy in the first six weeks, and that is why the best-value packages include a rehab plan and a therapist you can reach after you go home.",
        ],
        "includes": ["Implant (confirm make and whether it is in the package)", "Robotic or navigation charges", "Physiotherapy sessions in hospital", "Discharge medication"],
        "suited": ["Advanced osteoarthritis", "Failed previous knee surgery", "Patients on a long public waiting list"],
        "note": "Implant choice moves the price by thousands. Ask for the brand, the model and whether revision implants are priced separately.",
    },
    {
        "slug": "hip-replacement",
        "name": "Total Hip Replacement",
        "cat": "Orthopaedics",
        "short": "Ceramic or metal-on-poly hip replacement, including anterior and robotic approaches.",
        "india": "4,450 – 7,650", "us": "35,000 – 60,000", "uk": "14,000 – 20,000",
        "hosp": "5 days", "stay": "14 days",
        "intro": [
            "Hip replacement restores a joint destroyed by arthritis, avascular necrosis or injury. Modern bearings last 15–25 years in most patients.",
            "Avascular necrosis of the hip is common in patients treated with steroids, and Indian units see a high volume of it, which means experienced hands and predictable recovery pathways.",
        ],
        "includes": ["Implant and bearing couple (confirm material)", "Surgical and anaesthesia fees", "Hospital stay and physiotherapy", "Post-operative X-ray"],
        "suited": ["Advanced hip arthritis", "Avascular necrosis", "Patients who need to walk without pain again"],
        "note": "Ask about the bearing material and the hospital's revision rate for the implant they quote.",
    },
    {
        "slug": "spinal-fusion",
        "name": "Multi-Level Spinal Fusion",
        "cat": "Orthopaedics",
        "short": "Instrumented fusion for instability, scoliosis or multi-level degenerative disease.",
        "india": "7,450 – 12,400", "us": "80,000 – 200,000", "uk": "30,000 – 50,000",
        "hosp": "8 days", "stay": "18–21 days",
        "intro": [
            "Spinal fusion joins two or more vertebrae with bone graft and screws to stop painful movement. It is major surgery, and the decision to do it deserves a second opinion.",
            "Implant cost dominates the bill: pedicle screws, rods and cages are priced per level. A quote that says how many levels are being fused, and with which system, is the only one you can compare.",
        ],
        "includes": ["Neurosurgeon or spine surgeon fees", "Implants per level (confirm count)", "Intra-operative neuromonitoring", "Post-operative imaging"],
        "suited": ["Spondylolisthesis with instability", "Adult scoliosis", "Failed conservative treatment over months"],
        "note": "Get a second opinion on the number of levels. It is the single largest driver of both risk and cost.",
    },
    {
        "slug": "discectomy",
        "name": "Minimally Invasive Discectomy",
        "cat": "Orthopaedics",
        "short": "Keyhole surgery for a slipped disc pressing on a nerve.",
        "india": "2,550 – 4,200", "us": "20,000 – 45,000", "uk": "9,000 – 14,000",
        "hosp": "2 days", "stay": "10 days",
        "intro": [
            "A discectomy removes the fragment of disc pressing on a nerve root. Done through a small tubular retractor, most patients go home in 48 hours and walk the same day.",
            "It is a good fit for medical travel: short stay, fast recovery, and a clear decision rule. If the pain is not nerve pain, surgery will not fix it, and a good centre will tell you so.",
        ],
        "includes": ["Surgeon and anaesthesia fees", "Operating microscope or endoscope charges", "Two nights of care", "Physiotherapy instruction"],
        "suited": ["Sciatica with confirmed nerve compression", "Weakness or foot drop", "Failure of six weeks of conservative care"],
        "note": "Insist on an MRI review by the operating surgeon before you fly, not after you land.",
    },
    {
        "slug": "cancer-surgery",
        "name": "Robotic Cancer Surgery",
        "cat": "Oncology",
        "short": "Robotic and laparoscopic resections for prostate, colorectal, lung and gynaecological cancer.",
        "india": "6,700 – 11,000", "us": "40,000 – 90,000", "uk": "20,000 – 35,000",
        "hosp": "5 days", "stay": "21 days",
        "intro": [
            "Robotic platforms let a surgeon work through small incisions with wristed instruments. For prostate, rectal and some lung resections the recovery is shorter and blood loss lower than open surgery.",
            "Cancer care is a team decision, not a single operation. Ask for a tumour-board opinion that names the stage, the proposed resection, and the plan for chemotherapy or radiation before and after surgery.",
        ],
        "includes": ["Surgical oncology fees", "Robotic or laparoscopic system charges", "Histopathology", "Post-operative review"],
        "suited": ["Early-stage prostate, kidney or colorectal cancer", "Patients fit for a 3–5 hour operation", "Cases where a tumour board has reviewed the imaging"],
        "note": "Neoadjuvant or adjuvant therapy is usually billed separately. Ask for the full plan and its total cost, not just the surgery.",
    },
    {
        "slug": "bone-marrow-transplant",
        "name": "Bone Marrow Transplant",
        "cat": "Oncology",
        "short": "Autologous and allogeneic transplants for leukaemia, lymphoma and thalassaemia.",
        "india": "19,700 – 35,000", "us": "300,000 – 800,000", "uk": "120,000 – 220,000",
        "hosp": "30 days", "stay": "90 days",
        "intro": [
            "A bone marrow transplant replaces diseased marrow with healthy stem cells, either your own (autologous) or a donor's (allogeneic). It is the most resource-intensive treatment on this list: weeks in a protected ward, and complications that can extend the stay by months.",
            "India performs a high volume of thalassaemia and aplastic anaemia transplants, and several centres publish their survival data. Read those numbers, and ask what happens if the graft fails or the patient needs a second infusion.",
        ],
        "includes": ["Stem-cell collection and processing", "Conditioning chemotherapy", "Protected ward stay as listed", "Donor workup (allogeneic)"],
        "suited": ["Multiple myeloma and lymphoma (autologous)", "Leukaemia in remission", "Thalassaemia major with a matched sibling"],
        "note": "This is the treatment where a cheap quote is most dangerous. Ask for the centre's transplant volume and its complication policy in writing.",
    },
    {
        "slug": "chemotherapy-radiation",
        "name": "Chemotherapy & Radiation",
        "cat": "Oncology",
        "short": "Protocol-based medical oncology and precision radiotherapy, priced per cycle.",
        "india": "6,250 – 10,000", "us": "40,000 – 100,000", "uk": "25,000 – 45,000",
        "hosp": "Day care", "stay": "4–8 weeks",
        "intro": [
            "Many patients come to India not for an operation but for a full course of chemotherapy, targeted therapy or radiotherapy. The saving comes from drug pricing and from machine time, not from a shorter protocol.",
            "Treatment is delivered in cycles, so a single trip is often not enough. Plan for the possibility of returning, or of continuing the same protocol at home with a local oncologist supervising.",
        ],
        "includes": ["Oncology consultation and planning", "Drug cost per cycle (confirm regimen)", "Radiotherapy sessions as planned", "Day-care bed charges"],
        "suited": ["Patients whose regimen is unavailable or unaffordable at home", "Radiation plans needing newer machines", "Cases where a tumour board has set the protocol"],
        "note": "Ask for a written protocol with drug names and doses, so your oncologist at home can take over safely.",
    },
    {
        "slug": "breast-cancer-surgery",
        "name": "Breast Cancer Surgery",
        "cat": "Oncology",
        "short": "Lumpectomy or mastectomy with oncoplastic reconstruction in one sitting.",
        "india": "3,000 – 5,000", "us": "20,000 – 50,000", "uk": "12,000 – 20,000",
        "hosp": "3 days", "stay": "21 days",
        "intro": [
            "Breast-conserving surgery with oncoplastic techniques removes the tumour while keeping the shape of the breast. Sentinel-node biopsy usually avoids full axillary clearance.",
            "Oncoplastic surgery, where a breast surgeon and a plastic surgeon operate together, is now standard in Indian tertiary centres and is rarely available at this price elsewhere.",
        ],
        "includes": ["Surgical oncology fees", "Sentinel node biopsy", "Reconstruction (confirm scope)", "Histopathology and receptor testing"],
        "suited": ["Early breast cancer", "Patients wanting reconstruction at the same time", "Cases needing receptor testing before treatment"],
        "note": "Confirm whether reconstruction, radiotherapy and hormonal therapy are inside the quote or billed later.",
    },
    {
        "slug": "whipple",
        "name": "Whipple Procedure",
        "cat": "Oncology",
        "short": "Pancreaticoduodenectomy for pancreatic and periampullary tumours.",
        "india": "8,000 – 13,250", "us": "80,000 – 150,000", "uk": "35,000 – 55,000",
        "hosp": "12 days", "stay": "30 days",
        "intro": [
            "The Whipple is one of the most demanding operations in general surgery: the head of the pancreas, duodenum, bile duct and part of the stomach are removed and three connections rebuilt.",
            "Outcomes depend almost entirely on how many the surgeon does each year. Ask for the centre's annual volume and its leak and mortality rates. A high-volume centre in India will quote numbers that many Western hospitals cannot match on cost.",
        ],
        "includes": ["Hepatobiliary surgeon fees", "ICU stay as listed", "Histopathology", "Nutritional support in hospital"],
        "suited": ["Resectable pancreatic head tumours", "Ampullary and bile-duct tumours", "Patients fit enough for a long operation"],
        "note": "Extended ICU and drainage procedures are common. Check the policy for complications before you commit.",
    },
    {
        "slug": "bariatric-surgery",
        "name": "Bariatric Surgery",
        "cat": "Digestive & Metabolic",
        "short": "Gastric sleeve or bypass with a year of dietitian follow-up.",
        "india": "3,900 – 6,450", "us": "15,000 – 30,000", "uk": "9,000 – 15,000",
        "hosp": "3 days", "stay": "12–14 days",
        "intro": [
            "Sleeve gastrectomy and gastric bypass produce durable weight loss in people with a BMI above 35, or above 30 with diabetes and other metabolic disease.",
            "The operation is the easy part. Success depends on a protein-first diet, supplements for life and regular blood tests. Choose a programme that stays in touch for at least a year, and expect to pay for that follow-up.",
        ],
        "includes": ["Laparoscopic surgical fees", "Staples and consumables", "Dietitian consultation in hospital", "Early follow-up review"],
        "suited": ["BMI 35+ with or without comorbidity", "Type 2 diabetes with BMI 30+", "Patients who have tried supervised dieting"],
        "note": "Ask what the programme costs for the 12 months after surgery, not only the hospital bill.",
    },
    {
        "slug": "ivf",
        "name": "IVF with ICSI",
        "cat": "Fertility",
        "short": "One complete IVF cycle with ICSI, including embryo freezing options.",
        "india": "3,050 – 4,700", "us": "15,000 – 30,000", "uk": "7,000 – 12,000",
        "hosp": "Day care", "stay": "21 days",
        "intro": [
            "IVF with intracytoplasmic sperm injection fertilises eggs in the laboratory and transfers an embryo to the uterus. One cycle takes about three weeks from stimulation to transfer.",
            "Success rates fall sharply with maternal age, so a clinic quoting a headline percentage without an age breakdown is telling you very little. Ask for live-birth rates for your age band, and how many cycles that figure is based on.",
        ],
        "includes": ["One stimulation cycle and monitoring scans", "Egg retrieval and ICSI", "Embryo transfer", "One year of embryo storage (confirm)"],
        "suited": ["Blocked or damaged fallopian tubes", "Male-factor infertility", "Couples who have failed simpler treatment"],
        "note": "The quoted price is often for one cycle. Ask what a second cycle costs and whether donor eggs or PGT testing are extra.",
    },
    {
        "slug": "kidney-transplant",
        "name": "Kidney Transplant",
        "cat": "Transplants",
        "short": "Living-donor kidney transplantation with a full workup and immunosuppression plan.",
        "india": "on request", "us": "—", "uk": "—",
        "hosp": "12 days", "stay": "60–90 days",
        "intro": [
            "Kidney transplantation is the best long-term treatment for end-stage renal disease, but in India it is governed by the Transplantation of Human Organs Act: the donor must be a near relative, or the pairing must be approved by a state authorisation committee.",
            "No ethical hospital will transplant a foreign patient with an unrelated paid donor. If a facilitator offers a 'ready donor', walk away and report it. The paperwork, the HLA matching and the committee approval are the substance of the programme.",
        ],
        "includes": ["Recipient and donor workup", "Surgery and hospital stay", "Induction and initial immunosuppression", "Nephrology follow-up before departure"],
        "suited": ["End-stage renal disease on dialysis", "A willing, documented near-relative donor", "Patients able to commit to lifelong immunosuppression"],
        "note": "Costs depend on donor workup and complication risk, so treat any fixed price with suspicion and ask for a line-by-line estimate.",
    },
    {
        "slug": "liver-transplant",
        "name": "Liver Transplant",
        "cat": "Transplants",
        "short": "Living-donor and deceased-donor liver transplantation at high-volume centres.",
        "india": "on request", "us": "—", "uk": "—",
        "hosp": "21 days", "stay": "75–90 days",
        "intro": [
            "India is one of the world's largest living-donor liver transplant markets, with several centres performing more than a hundred a year. For a foreign patient, the donor must again be a documented near relative.",
            "Expect a month in India before surgery for evaluation, and two to three months after. This is a programme, not a procedure, and the estimate should cover the donor's surgery, the recipient's ICU stay and the immunosuppression that follows.",
        ],
        "includes": ["Recipient and donor evaluation", "Both operations", "ICU and ward stay", "Immunosuppression to discharge"],
        "suited": ["Cirrhosis with decompensation", "Acute liver failure", "Selected liver tumours within criteria"],
        "note": "Ask for the centre's one-year graft survival figure and how many living-donor transplants it did last year.",
    },
    {
        "slug": "kidney-stone",
        "name": "Kidney Stone Surgery",
        "cat": "Urology",
        "short": "Laser lithotripsy and PCNL for stones that will not pass.",
        "india": "2,000 – 3,300", "us": "15,000 – 30,000", "uk": "6,000 – 10,000",
        "hosp": "2 days", "stay": "8 days",
        "intro": [
            "Stones are removed with a laser passed through the urethra (RIRS) or through a small puncture in the back (PCNL) when they are large or stuck.",
            "Recovery is quick and the trip is short, which makes this one of the most common reasons for a first medical visit to India. Stone analysis afterwards matters: it tells you how to stop them coming back.",
        ],
        "includes": ["Urologist fees", "Laser and scope charges", "Hospital stay and stent", "Stone analysis"],
        "suited": ["Stones over 6–8 mm", "Stones causing obstruction or infection", "Recurrent stone formers"],
        "note": "Confirm whether stent removal happens before you fly or needs a second visit.",
    },
    {
        "slug": "prostate-surgery",
        "name": "Prostate Surgery (TURP / HoLEP)",
        "cat": "Urology",
        "short": "Endoscopic relief for an enlarged prostate, including holmium laser enucleation.",
        "india": "1,750 – 3,000", "us": "12,000 – 25,000", "uk": "7,000 – 11,000",
        "hosp": "3 days", "stay": "10 days",
        "intro": [
            "TURP and HoLEP relieve urinary obstruction from benign prostatic enlargement. HoLEP removes the whole adenoma and has a lower re-treatment rate, at the cost of a longer operation.",
            "Patients on blood thinners need a clear peri-operative plan, and this is where a good pre-travel consultation earns its keep.",
        ],
        "includes": ["Urologist and anaesthesia fees", "Laser or resection equipment", "Hospital stay and catheter care", "Post-operative flow review"],
        "suited": ["Bothersome lower urinary tract symptoms", "Recurrent retention", "Patients fit for a 60–90 minute procedure"],
        "note": "Ask how long a catheter stays in and whether you will be discharged with one.",
    },
    {
        "slug": "hysterectomy",
        "name": "Laparoscopic Hysterectomy",
        "cat": "Gynaecology",
        "short": "Keyhole removal of the uterus for fibroids, bleeding or adenomyosis.",
        "india": "2,050 – 3,350", "us": "15,000 – 35,000", "uk": "9,000 – 14,000",
        "hosp": "2 days", "stay": "10 days",
        "intro": [
            "Laparoscopic hysterectomy removes the uterus through small incisions, with a shorter recovery than open surgery. Whether the ovaries are kept depends on your age and history, and that decision should be made before you travel.",
            "Fibroids are the most common reason, and Indian gynaecologists see a very high volume of them.",
        ],
        "includes": ["Gynaecologist and anaesthesia fees", "Laparoscopic consumables", "Hospital stay", "Histopathology"],
        "suited": ["Symptomatic fibroids", "Adenomyosis", "Failure of medical management"],
        "note": "Confirm whether ovary removal or pelvic-floor repair is included; both change the price and the recovery.",
    },
    {
        "slug": "gallbladder",
        "name": "Gallbladder Removal",
        "cat": "Digestive & Metabolic",
        "short": "Laparoscopic cholecystectomy, usually a one-night stay.",
        "india": "1,400 – 2,150", "us": "12,000 – 25,000", "uk": "6,000 – 10,000",
        "hosp": "1 day", "stay": "7 days",
        "intro": [
            "Keyhole removal of the gallbladder is the standard treatment for symptomatic gallstones. Most patients are discharged the next day and back to normal eating within a week.",
            "It is the cheapest operation on this list and the one most often bundled into a short trip with a holiday attached.",
        ],
        "includes": ["Surgeon and anaesthesia fees", "Laparoscopic consumables", "One night of care", "Discharge review"],
        "suited": ["Symptomatic gallstones", "Recurrent biliary colic", "Cholecystitis after the acute phase"],
        "note": "Ask whether an intra-operative cholangiogram is included; it is added when stones are suspected in the bile duct.",
    },
    {
        "slug": "dental-implants",
        "name": "Dental Implants",
        "cat": "Dental",
        "short": "Single implants, full-arch rehabilitation and zirconia crowns.",
        "india": "on request", "us": "—", "uk": "—",
        "hosp": "Day care", "stay": "10–14 days",
        "intro": [
            "Implant dentistry replaces missing teeth with titanium posts and ceramic crowns. Full-arch cases need two visits several months apart, because the bone has to integrate before the final teeth are fitted.",
            "Implant brand matters more than the country: a system with a documented 10-year record and a local distributor is worth paying for.",
        ],
        "includes": ["Implant fixture and abutment", "Crown or bridge", "CBCT planning", "Review before departure"],
        "suited": ["Single or multiple missing teeth", "Full-arch rehabilitation", "Patients with adequate bone volume"],
        "note": "Ask for the implant brand and its warranty, and whether the second visit's work is included.",
    },
    {
        "slug": "cosmetic-surgery",
        "name": "Cosmetic & Reconstructive Surgery",
        "cat": "Cosmetic",
        "short": "Rhinoplasty, liposuction, body contouring and post-burn reconstruction.",
        "india": "on request", "us": "—", "uk": "—",
        "hosp": "1–2 days", "stay": "14 days",
        "intro": [
            "India's plastic surgery units do a large volume of reconstructive work, particularly after burns and cancer, and a growing volume of aesthetic surgery.",
            "Cosmetic procedures are the least regulated part of medical travel. Check that the surgeon holds an MCh or DNB in plastic surgery and operates in a hospital with intensive-care backup, not a clinic with a theatre attached.",
        ],
        "includes": ["Surgeon and anaesthesia fees", "Facility and implants where relevant", "Compression garments and dressings", "Review before departure"],
        "suited": ["Reconstructive needs after burns or cancer", "Aesthetic procedures with realistic expectations", "Patients who can stay for suture removal"],
        "note": "Ask for the surgeon's qualification and the facility's accreditation, and get the revision policy in writing.",
    },
]

CATEGORIES = ["Cardiac", "Orthopaedics", "Oncology", "Transplants", "Fertility",
              "Digestive & Metabolic", "Urology", "Gynaecology", "Dental", "Cosmetic"]

# ---------------------------------------------------------------- destinations
DESTINATIONS = [
    {
        "slug": "delhi-ncr",
        "city": "Delhi NCR",
        "region": "North India",
        "blurb": "The largest concentration of private tertiary hospitals in the country, and the easiest arrival point from Central Asia, Iraq and Afghanistan.",
        "strengths": ["Cardiac surgery and transplants", "Oncology and bone marrow transplant", "Neurosciences and orthopaedics"],
        "practical": "Indira Gandhi International is a direct hub for Gulf, Central Asian and European carriers. Winters are cold and polluted; October to March suits most patients.",
    },
    {
        "slug": "mumbai",
        "city": "Mumbai",
        "region": "West India",
        "blurb": "India's financial capital, with long-established private hospitals and the country's deepest bench of specialist surgeons.",
        "strengths": ["Oncology and robotic surgery", "Neurosurgery", "Paediatric cardiac care"],
        "practical": "Chhatrapati Shivaji Maharaj International has direct flights from Africa, the Gulf and Europe. Monsoon runs June to September; travel is easier between November and February.",
    },
    {
        "slug": "chennai",
        "city": "Chennai",
        "region": "South India",
        "blurb": "The cardiac and transplant capital of India, and the closest major hub for Sri Lanka and Bangladesh.",
        "strengths": ["Cardiac surgery", "Organ transplantation", "Proton therapy and advanced oncology"],
        "practical": "Direct flights from Colombo, Dhaka and Southeast Asia. Hot and humid most of the year; the coast is a short drive from the hospital district.",
    },
    {
        "slug": "bengaluru",
        "city": "Bengaluru",
        "region": "South India",
        "blurb": "Mild weather, strong tertiary hospitals and the most comfortable city in India for a long recovery stay.",
        "strengths": ["Orthopaedics and sports injury", "Oncology", "Neurology and spine"],
        "practical": "Kempegowda International connects to the Gulf, Europe and Southeast Asia. The mildest climate of the big hubs, which helps patients who cannot tolerate heat.",
    },
    {
        "slug": "hyderabad",
        "city": "Hyderabad",
        "region": "South India",
        "blurb": "A fast-growing hub for organ transplants and oncology, with newer facilities and shorter waiting times.",
        "strengths": ["Liver and kidney transplant", "Oncology", "Cardiac care"],
        "practical": "Rajiv Gandhi International has direct Gulf and Southeast Asian routes. Summers are very hot; November to February is the comfortable window.",
    },
    {
        "slug": "kochi-kerala",
        "city": "Kochi & Kerala",
        "region": "South India",
        "blurb": "Where conventional medicine meets Ayurveda: accredited hospitals alongside traditional treatment centres.",
        "strengths": ["Ayurveda and wellness programmes", "Cardiac and general surgery", "Post-operative recovery stays"],
        "practical": "Cochin International is a direct entry point from the Gulf. The monsoon (June–August) is the traditional season for Ayurvedic treatment.",
    },
    {
        "slug": "jaipur",
        "city": "Jaipur",
        "region": "North India",
        "blurb": "A quieter alternative to Delhi with accredited private hospitals and far less congestion.",
        "strengths": ["Orthopaedics", "Oncology", "General and laparoscopic surgery"],
        "practical": "Easy domestic connection from Delhi and direct international flights from the Gulf. Good for patients who want a calmer city and a shorter commute.",
    },
    {
        "slug": "ahmedabad",
        "city": "Ahmedabad",
        "region": "West India",
        "blurb": "A low-cost, high-volume medical city with strong cardiac and oncology programmes.",
        "strengths": ["Cardiac surgery", "Oncology", "Nephrology and urology"],
        "practical": "Sardar Vallabhbhai Patel International has Gulf connections. Very hot in summer; the most budget-friendly of the major hubs.",
    },
]

# ---------------------------------------------------------------- hospitals
# Examples only. Accreditation status changes and must be checked in the
# NABH and JCI directories before a patient relies on it.
HOSPITAL_GROUPS = [
    ("Apollo Hospitals", "Chennai, Hyderabad, Delhi, Bengaluru, Mumbai", "Cardiac, oncology, transplants"),
    ("Fortis Healthcare", "Delhi NCR, Mumbai, Bengaluru, Chennai", "Cardiac, orthopaedics, oncology"),
    ("Medanta — The Medicity", "Gurugram (Delhi NCR)", "Cardiac, liver transplant, neurosciences"),
    ("Max Healthcare", "Delhi NCR, Mumbai, Mohali", "Oncology, cardiac, orthopaedics"),
    ("Manipal Hospitals", "Bengaluru, Mangaluru, Delhi, Jaipur", "Cardiac, oncology, orthopaedics"),
    ("Narayana Health", "Bengaluru, Kolkata, Delhi NCR", "Cardiac surgery, paediatric cardiac"),
    ("Aster DM Healthcare", "Kochi, Bengaluru, Hyderabad", "Cardiac, oncology, orthopaedics"),
    ("Amrita Hospital", "Kochi, Faridabad", "Transplants, oncology, neurosciences"),
    ("Christian Medical College (CMC)", "Vellore", "Complex medicine, surgery, haematology"),
    ("Kokilaben Dhirubhai Ambani Hospital", "Mumbai", "Oncology, neurosciences, robotic surgery"),
    ("Sir Ganga Ram Hospital", "New Delhi", "Transplants, gastroenterology, cardiac"),
    ("Lilavati Hospital", "Mumbai", "Cardiac, oncology, orthopaedics"),
]

# ---------------------------------------------------------------- FAQ
FAQ = [
    ("Do I need a visa to come to India for treatment?",
     "Yes. The medical visa (code M-1) is the standard route, with an attendant visa (M-2) for one or two family members. From November 2026 the medical visa carries a default one-year validity with multiple entries, and the e-medical visa is available to nationals of 171 countries. AYUSH treatment has its own codes (M-3 and M-4). Apply only on the Government of India portal, indianvisaonline.gov.in: consulates warn about look-alike sites that charge for the same form."),
    ("How much can I actually save compared with my own country?",
     "For surgery, published package ranges put Indian private hospitals at roughly 60–90% below US list prices and 50–80% below UK private prices. The saving narrows once you add flights, accommodation, a companion's costs and any complication. Budget the treatment quote plus 20–30% for the trip itself, and keep a reserve for the unexpected."),
    ("What is included in a quoted package?",
     "Usually surgeon and anaesthesia fees, the hospital stay for a stated number of days, standard consumables, and pre-discharge review. Implants, ICU days beyond the stated limit, blood products, specialised drugs, complications and revision surgery are frequently excluded. Ask for a line-by-line estimate that names the implant brand and the number of ICU days included."),
    ("Is the quality really comparable to a Western hospital?",
     "India has around 1,300 NABH-accredited hospitals and a few dozen JCI-accredited ones. Accreditation is a floor, not a guarantee: outcomes depend on the individual surgeon's volume for your procedure and on the hospital's intensive-care capacity. Ask for both, in numbers."),
    ("Can I get a second opinion before I travel?",
     "Yes, and you should. Send your reports, imaging and a short history; a specialist should confirm the diagnosis, name the operation and give a written estimate before you book a flight. If a facilitator cannot get you that, they are selling travel, not care."),
    ("How long do I need to stay in India?",
     "It depends on the treatment. A gallbladder or stone operation needs about a week. A knee replacement needs two weeks. Cardiac surgery needs three. A bone marrow or liver transplant needs two to three months. Each treatment page on this site lists an indicative hospital stay and total stay."),
    ("Can my family member come with me?",
     "Yes. The medical attendant visa (M-2) is issued alongside the patient's visa and is co-terminus with it. Most hospitals allow one attendant to stay in the room, and international patient departments can arrange accommodation for others nearby."),
    ("What about my medication and follow-up after I go home?",
     "Ask for a discharge summary that names every drug, dose and duration, plus the original imaging and histopathology reports. Arrange a teleconsultation for two to six weeks after you return, and give your own doctor the operative notes. Weak aftercare is the most common complaint about medical travel, and it is fixable if you plan it before you leave."),
    ("Does my health insurance work in India?",
     "Usually not directly. Most international insurers do not have direct-billing arrangements with Indian hospitals, so you pay and claim reimbursement afterwards. Ask your insurer for pre-authorisation before travel, keep every invoice and discharge document, and check whether the hospital will issue the itemised bills your insurer requires."),
    ("How do I pay a hospital in India?",
     "Large hospitals accept international cards, wire transfers and, in many cases, cash in foreign currency with a receipt. Ask for the final estimate in writing, confirm the exchange-rate basis, and never hand cash to an individual facilitator. Pay the hospital directly wherever possible."),
    ("What if something goes wrong during treatment?",
     "Ask before you book: what the hospital's complication policy is, whether a revision operation is charged, and who is the patient-relations contact for international patients. India has no single ombudsman for foreign patients, so the hospital's own grievance process and your embassy are your routes. Keep copies of everything."),
    ("Do I need travel insurance?",
     "Yes, and specifically a policy that covers medical complications and repatriation, not just lost luggage. Declare the treatment you are travelling for; an undeclared pre-existing condition is the most common reason a claim is refused."),
]

# ---------------------------------------------------------------- sources
SOURCES = [
    ("Press Information Bureau, Ministry of Tourism", "Promotion of Medical Value Travel, 21 December 2026 (Bureau of Immigration arrival figures reported to Parliament, visa changes, Heal in India portal)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352269&lang=1&reg=3"),
    ("Press Information Bureau", "Medical and Wellness Tourism in India, 2 May 2026", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/may/doc202652862301.pdf"),
    ("ThePrint", "India rolling out red carpet for medical tourists, but hidden costs & care gaps could spoil experience, 26 December 2026", "https://theprint.in/health/india-rolling-out-red-carpet-for-medical-tourists-but-hidden-costs-care-gaps-could-spoil-experience/3136827/"),
    ("ETHealthworld", "India's medical tourism market to nearly double to $16.2 bn by 2030", "https://health.economictimes.indiatimes.com/news/policy/indias-medical-tourism-market-to-nearly-double-to-16-2-bn-by-2030-govt/130727123"),
    ("Heal in India (SEPC)", "Official national MVT portal", "https://www.indiahealthcaretourism.com/about-us"),
    ("NABH", "Find an accredited healthcare organisation", "https://nabh.co/find-a-healthcare-organisation/"),
    ("India Care Bridge", "Treatment cost comparisons, India vs UK, US and UAE (2026)", "https://indiacarebridge.com/compare"),
    ("Indian Visa Online", "e-Visa application (Government of India)", "https://indianvisaonline.gov.in/evisa/tvoa.html"),
]

# ---------------------------------------------------------------- key numbers
STATS = {
    "arrivals_2025": "5,07,244",
    "arrivals_2024": "6,44,387",
    "arrivals_2023": "6,59,356",
    "arrivals_2026_oct": "5.2 lakh+",
    "market_2025": "$8.7 bn",
    "market_2030": "$16.2 bn",
    "nabh": "1,299+",
}

TOP_SOURCES_2025 = [
    ("Bangladesh", "3,25,127"), ("Iraq", "30,989"), ("Uzbekistan", "13,699"),
    ("Somalia", "11,506"), ("Turkmenistan", "10,231"), ("Oman", "9,738"),
    ("Kenya", "9,357"), ("Sudan", "7,917"), ("Tanzania", "6,831"),
    ("Ethiopia", "6,510"), ("Mauritius", "5,687"), ("United States", "2,757"),
    ("United Kingdom", "1,117"), ("Canada", "706"), ("Australia", "459"),
]


# ---------------------------------------------------------------- company model
MODEL = [
    ("Patients",
     "One point of contact for the specialist opinion, the estimate, the visa, the flight, the hotel and the follow-up call.",
     "For patients"),
    ("Hospitals",
     "A managed international patient channel: pre-screened cases, complete documentation, and patients who arrive prepared.",
     "For hospitals"),
    ("Hotels & travel",
     "Long-stay accommodation and ground transport booked around an admission date, with medical-grade flexibility.",
     "For partners"),
]

SERVICES = [
    ("Case management", "clipboard",
     "Records collected, translated where needed and routed to the right specialist. One named case manager from first enquiry to discharge summary."),
    ("Specialist opinion", "chat",
     "A written opinion from a named surgeon at an accredited hospital, with the alternatives and the risks set out, before any money is committed."),
    ("Cost estimate", "wallet",
     "A line-by-line estimate in the patient's currency, with the exclusions named. We do not mark up hospital prices."),
    ("Visa & documentation", "doc",
     "Hospital invitation letter, M-1 and M-2 applications, FRRO extensions, and a document check before the embassy sees it."),
    ("Travel & accommodation", "plane",
     "Flights timed to the admission date, hotels and serviced apartments within minutes of the hospital, airport transfers, interpreter."),
    ("Aftercare coordination", "clock",
     "Discharge paperwork in English, a teleconsult booked before departure, and a written handover to the patient's own doctor at home."),
]

PARTNER_TYPES = [
    ("Hospitals & clinics",
     "We bring documented, pre-qualified international patients to accredited hospitals and share the case file before arrival, so the clinical team is not starting from zero.",
     ["Fixed service and marketing fee agreements", "International patient desk support", "Pre-arrival case documentation", "Monthly settlement, audited", "No exclusivity required"]),
    ("Hotels & serviced apartments",
     "Medical stays are not leisure stays. Guests arrive with a companion, need late check-out, early breakfast, wheelchair access and quiet floors, and leave dates that move.",
     ["Room blocks around admission dates", "Flexible cancellation terms", "Accessible rooms and in-room dining", "Direct billing with AEMEKA"]),
    ("Travel companies & airlines",
     "Flight changes after surgery are the most common avoidable cost in medical travel. We work with carriers and agencies on changeable fares and medical clearance.",
     ["Changeable and refundable fare structures", "Stretcher and oxygen clearance support", "Airport meet-and-assist", "Volume agreements"]),
    ("Agents & referrers",
     "Clinics, insurers and employers in source markets refer patients. Referrers get a tracked case, not a WhatsApp thread.",
     ["Case tracking with status updates", "Documented fee terms", "Compliance checks on every referral", "No patient poaching"]),
]

PLATFORM = [
    ("Patient portal", "Upload records, track the opinion and estimate, pay the hospital, download discharge papers, book the follow-up call."),
    ("Partner portal", "Hospitals, hotels and travel partners see the cases referred to them, their documents, their settlement statements."),
    ("Agent portal", "Source-market referrers submit and track cases, with fee statements and compliance checks attached to each one."),
    ("Admin panel", "Case pipeline, document verification, partner agreements, invoicing and settlement, audit trail."),
    ("Database & integrations", "One record per patient journey, with hospital, hotel and travel systems connected through APIs rather than email."),
    ("Security & compliance", "Role-based access, encryption at rest, consent records and retention rules built for health data, not retrofitted."),
]
