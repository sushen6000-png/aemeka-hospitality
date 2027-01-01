# -*- coding: utf-8 -*-
"""Layout, shared components and page shell."""
import json
from site_data import SITE

NAV = [
    ("treatments.html", "Treatments"),
    ("hospitals.html", "Hospitals"),
    ("medical-travel.html", "Medical travel"),
    ("Services", [
        ("accommodation.html", "Accommodation"),
        ("second-opinion.html", "Second medical opinion"),
        ("online-consultation.html", "Online consultation"),
        ("medical-records.html", "Medical records"),
        ("airport-transport.html", "Airport pickup & transport"),
        ("insurance.html", "Travel & medical insurance"),
        ("patient-support.html", "Patient support"),
        ("corporate-healthcare.html", "Corporate healthcare"),
    ]),
    ("Partners", [
        ("partners.html", "Partner with us"),
        ("become-an-agent.html", "Become an agent"),
    ]),
    ("Company", [
        ("about.html", "About AEMEKA"),
        ("platform.html", "The platform"),
        ("blog.html", "Health blog & resources"),
        ("contact.html", "Contact us"),
    ]),
]

ICONS = {
    "heart": '<path d="M12 20s-7-4.3-7-9.2A4.2 4.2 0 0 1 12 7a4.2 4.2 0 0 1 7 3.8C19 15.7 12 20 12 20Z"/>',
    "bone": '<path d="M7 7a2 2 0 1 1 2-2 2 2 0 1 1 2 2l4 4a2 2 0 1 1 2 2 2 2 0 1 1-2 2l-4-4a2 2 0 1 1-2-2 2 2 0 1 1-2-2Z"/>',
    "ribbon": '<path d="M12 3a4 4 0 0 1 4 4c0 2-1.4 3.2-2.2 4.4L12 21l-1.8-9.6C9.4 10.2 8 9 8 7a4 4 0 0 1 4-4Z"/>',
    "drop": '<path d="M12 3s6 6.2 6 10a6 6 0 0 1-12 0c0-3.8 6-10 6-10Z"/>',
    "baby": '<circle cx="12" cy="12" r="7"/><path d="M9.5 11h.01M14.5 11h.01M9.5 15a4 4 0 0 0 5 0"/>',
    "stomach": '<path d="M8 4v6a5 5 0 0 0 5 5h1a4 4 0 0 0 0-8"/><path d="M8 4h4"/>',
    "kidney": '<path d="M9 4c3 0 4 2.5 4 5s-1 7-4 7-4-2-4-5 1-7 4-7Z"/><path d="M15 8c1.5 1.5 1.5 6.5 0 8"/>',
    "tooth": '<path d="M8 3c2 0 2.5 1 4 1s2-1 4-1 3 2 3 5-1 3-1.5 5-.5 8-2.5 8-1-6-3-6-1 6-3 6-2-6-2.5-8S5 8 5 6s1-3 3-3Z"/>',
    "sparkle": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8Z"/><path d="M18 16l.9 2.1L21 19l-2.1.9L18 22l-.9-2.1L15 19l2.1-.9Z"/>',
    "clipboard": '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4V3h6v1M9 10h6M9 14h4"/>',
    "globe": '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.5 2.5 2.5 13 0 16M12 4c-2.5 2.5-2.5 13 0 16"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6Z"/><path d="M9 12l2 2 4-4"/>',
    "plane": '<path d="M10 21l2-6 7-7-2-2-7 7-6 2 3 2 3 4Z"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5"/>',
    "wallet": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M16 14h2"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4Z"/>',
    "clock": '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
    "check": '<path d="M5 12l4 4 10-10"/>',
    "leaf": '<path d="M5 19c0-8 5-13 14-13 0 9-5 14-14 13Z"/><path d="M9 15c2-3 5-5 8-6"/>',
}

CAT_ICON = {
    "Cardiac": "heart", "Orthopaedics": "bone", "Oncology": "ribbon",
    "Transplants": "drop", "Fertility": "baby", "Digestive & Metabolic": "stomach",
    "Urology": "kidney", "Gynaecology": "baby", "Dental": "tooth", "Cosmetic": "sparkle",
}


def icon(name, cls=""):
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true">%s</svg>') % (cls, ICONS.get(name, ICONS["sparkle"]))


BRAND_MARK = ('<svg class="brand-mark" viewBox="0 0 40 40" aria-hidden="true">'
              '<rect width="40" height="40" rx="10" fill="#0B2237"/>'
              '<path d="M20 9.5 28.4 30.5M20 9.5 11.6 30.5" fill="none" stroke="#F4EFE6" stroke-width="1.7" stroke-linecap="round"/>'
              '<path d="M14.7 24.2h10.6" fill="none" stroke="#BE9569" stroke-width="1.7" stroke-linecap="round"/>'
              '</svg>')


def header(active):
    parts = []
    for item in NAV:
        if isinstance(item[1], str):
            href, label = item
            cur = ' aria-current="page"' if href == active else ""
            parts.append('<a href="%s"%s>%s</a>' % (href, cur, label))
        else:
            label, children = item
            is_cur = any(h == active for h, _ in children)
            links = "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == active else "", l)
                            for h, l in children)
            cur = ' is-current' if is_cur else ""
            parts.append(
                '<div class="nav-drop%s">'
                '<button type="button" class="nav-drop-btn" aria-expanded="false">%s'
                '<svg viewBox="0 0 12 12" aria-hidden="true" width="10" height="10"><path d="M2 4.5 6 8.5 10 4.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>'
                '</button><div class="nav-drop-menu">%s</div></div>' % (cur, label, links))
    return """
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html"><img class="brand-logo" src="aemeka-logo.png" alt="%s" width="180" height="38"></a>
    <nav class="nav" id="nav">%s</nav>
    <div class="header-cta">
      <a class="btn btn--primary" href="contact.html">Start a case</a>
      <button class="nav-toggle" id="navToggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>""" % (SITE["name"], "".join(parts))


def contact_block():
    """Email always; the phone line only once a business number is approved."""
    phone = SITE.get("phone_display") or ""
    if phone:
        return "%s<br>%s" % (SITE["email"], phone)
    return ("%s\n"
            "        <!-- PHONE: no business number has been approved for the site yet."
            " When one is, add it here as a second line: <br>+91 ... -->" % SITE["email"])


def identity_line():
    """The contact identity in the footer bottom: the email, plus a domain once one is owned."""
    domain = SITE.get("domain") or ""
    if domain:
        return "%s · %s" % (domain, SITE["email"])
    return SITE["email"]


def footer():
    return """
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html"><img class="brand-logo" src="aemeka-logo.png" alt="%s" width="142" height="30"></a>
        <p>We manage treatment, travel and stay for international patients in India, and the agreements with the hospitals, hotels and travel partners who deliver it.</p>
        <p style="margin-top:.9rem;font-size:.82rem">%s</p>
      </div>
      <div>
        <h5>Treatment &amp; travel</h5>
        <a href="treatments.html">Treatments</a>
        <a href="hospitals.html">Hospitals &amp; doctors</a>
        <a href="medical-travel.html">Medical travel</a>
        <a href="costs.html">Costs</a>
        <a href="destinations.html">Cities</a>
        <a href="visa.html">Medical visa</a>
        <a href="faq.html">FAQ</a>
      </div>
      <div>
        <h5>Services</h5>
        <a href="accommodation.html">Accommodation</a>
        <a href="second-opinion.html">Second opinion</a>
        <a href="online-consultation.html">Online consultation</a>
        <a href="medical-records.html">Medical records</a>
        <a href="airport-transport.html">Airport pickup</a>
        <a href="insurance.html">Insurance</a>
        <a href="patient-support.html">Patient support</a>
        <a href="corporate-healthcare.html">Corporate healthcare</a>
      </div>
      <div>
        <h5>Company &amp; partners</h5>
        <a href="partners.html">Partner with us</a>
        <a href="become-an-agent.html">Become an agent</a>
        <a href="platform.html">The platform</a>
        <a href="about.html">About AEMEKA</a>
        <a href="blog.html">Health blog</a>
        <a href="contact.html">Contact</a>
        <a href="privacy.html">Privacy</a>
        <a href="consent.html">Consent notice</a>
        <a href="terms.html">Terms</a>
        <a href="disclaimer.html">Medical disclaimer</a>
      </div>
    </div>
    <div class="disclaimer-box">
      <p><strong style="color:#CFCBC4">Medical disclaimer.</strong> AEMEKA Hospitality is a healthcare management and travel facilitation company. We are not a hospital, clinic or medical practice, and we do not provide medical advice. Information on this site is general; cost ranges are indicative package prices published in 2026 and vary by hospital, city and case. Always confirm the diagnosis, the surgeon and the written estimate before you travel.</p>
    </div>
    <div class="footer-bottom">
      <p>© %s %s. All rights reserved.</p>
      <p>%s</p>
    </div>
  </div>
</footer>""" % (SITE["name"],
              contact_block(),
              SITE["year"], SITE["name"], identity_line())


def page(path, title, description, body, active="", schema=None):
    ld = ""
    if schema:
        ld = '<script type="application/ld+json">%s</script>' % json.dumps(schema, ensure_ascii=False)
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="https://%s/%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:type" content="website">
<meta name="theme-color" content="#FAF8F5">
<meta property="og:site_name" content="%s">
<meta property="og:url" content="https://%s/%s">
<meta property="og:image" content="https://%s/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="AEMEKA Hospitality - healthcare travel to India, managed end to end">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://%s/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600;650;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="icon-512.png" sizes="512x512" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
%s
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
%s
<main id="main">
%s
</main>
%s
<script src="main.js"></script>
</body>
</html>""" % (title, description, SITE["base_url"], path, title, description,
              SITE["name"], SITE["base_url"], path, SITE["base_url"], SITE["base_url"],
              ld, header(active), body, footer())


def table(head, rows, note="", highlight=1):
    h = "".join("<th>%s</th>" % c for c in head)
    body = ""
    for r in rows:
        cells = ""
        for i, c in enumerate(r):
            cls = ""
            if i == 0:
                cls = ' class="name"'
            elif highlight is not None and i == highlight:
                cls = ' class="india"'
            cells += "<td%s>%s</td>" % (cls, c)
        body += "<tr>%s</tr>" % cells
    n = '<p class="table-note">%s</p>' % note if note else ""
    return '<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>%s' % (h, body, n)


def faq_block(items, start=1):
    out = []
    for q, a in items:
        out.append('<details class="faq"><summary>%s</summary><p>%s</p></details>' % (q, a))
    return "".join(out)


def cta_band(head="Want a written estimate before you book a flight?",
             text="Send your reports and scans. We will get a specialist opinion and a line-by-line cost estimate, usually within 48 hours.",
             primary=("contact.html", "Get a free opinion"),
             secondary=("costs.html", "See typical costs")):
    return """
<section class="section section--tight">
  <div class="wrap">
    <div class="cta-band">
      <div><h2>%s</h2><p>%s</p></div>
      <div class="btn-row">
        <a class="btn btn--accent" href="%s">%s</a>
        <a class="btn btn--onDark" href="%s">%s</a>
      </div>
    </div>
  </div>
</section>""" % (head, text, primary[0], primary[1], secondary[0], secondary[1])


def page_hero(h1, lede, crumbs, eyebrow=""):
    c = " / ".join('<a href="%s">%s</a>' % (h, t) for h, t in crumbs)
    eb = '<p class="eyebrow">%s</p>' % eyebrow if eyebrow else ""
    return """
<section class="page-hero">
  <div class="wrap">
    <div class="crumbs">%s</div>
    %s
    <h1>%s</h1>
    <p>%s</p>
  </div>
</section>""" % (c, eb, h1, lede)
