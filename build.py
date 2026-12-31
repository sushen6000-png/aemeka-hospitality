#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the static site into ./site."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from site_data import TREATMENTS, SITE          # noqa: E402
import pages_main                                # noqa: E402
import pages_plan                                # noqa: E402
import pages_info                                # noqa: E402
import pages_company                             # noqa: E402
import pages_sections                            # noqa: E402

OUT = os.path.join(HERE, "site")
if "--out" in sys.argv:
    OUT = os.path.abspath(sys.argv[sys.argv.index("--out") + 1])


def main():
    os.makedirs(OUT, exist_ok=True)
    pages = {}
    pages["index.html"] = pages_main.home()
    pages["treatments.html"] = pages_main.treatments()
    for t in TREATMENTS:
        pages["treatment-%s.html" % t["slug"]] = pages_main.treatment_detail(t)
    pages["destinations.html"] = pages_plan.destinations()
    pages["costs.html"] = pages_plan.costs()
    pages["hospitals.html"] = pages_plan.hospitals()
    pages["process.html"] = pages_plan.process()
    pages["visa.html"] = pages_plan.visa()
    pages["wellness.html"] = pages_plan.wellness()
    pages["partners.html"] = pages_company.partners()
    pages["platform.html"] = pages_company.platform()
    pages["medical-travel.html"] = pages_sections.medical_travel()
    pages["accommodation.html"] = pages_sections.accommodation()
    pages["second-opinion.html"] = pages_sections.second_opinion()
    pages["online-consultation.html"] = pages_sections.online_consultation()
    pages["medical-records.html"] = pages_sections.medical_records()
    pages["airport-transport.html"] = pages_sections.airport_transport()
    pages["insurance.html"] = pages_sections.insurance()
    pages["patient-support.html"] = pages_sections.patient_support()
    pages["corporate-healthcare.html"] = pages_sections.corporate()
    pages["become-an-agent.html"] = pages_sections.become_an_agent()
    pages["blog.html"] = pages_sections.blog()
    pages["about.html"] = pages_info.about()
    pages["faq.html"] = pages_info.faq()
    pages["contact.html"] = pages_info.contact()
    pages["privacy.html"] = pages_info.privacy()
    pages["consent.html"] = pages_info.consent()
    pages["terms.html"] = pages_info.terms()
    pages["disclaimer.html"] = pages_info.disclaimer()
    pages["404.html"] = pages_info.not_found()

    for name, html in pages.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(html)

    urls = "".join(
        "  <url><loc>https://%s/%s</loc></url>\n" % (SITE["base_url"], n)
        for n in pages if n != "404.html")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: https://%s/sitemap.xml\n" % SITE["base_url"])

    print("built %d pages into %s" % (len(pages), OUT))


if __name__ == "__main__":
    main()
