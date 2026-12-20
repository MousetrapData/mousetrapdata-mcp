#!/usr/bin/env python3
"""
Example 01: Zero-URL Hiring-Intent B2B Lead Generator
=====================================================
Finds companies with engineering or security roles stuck open 45-180 days
across 30,200+ direct employer ATS portals and enriches their corporate
domains with verified contact emails, E.164 phones, DNS MX/SPF/DMARC security
grades, and 230+ categorized tech-stack tags in one API call.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/01_hiring_intent_b2b_leads.py
"""

from __future__ import annotations

import json
import os
import urllib.request

TOKEN = os.environ.get("APIFY_API_TOKEN", "YOUR_APIFY_API_TOKEN")
ENDPOINT = (
    "https://api.apify.com/v2/acts/"
    "mousetrapdata~website-email-contact-tech-stack-scraper/"
    f"run-sync-get-dataset-items?token={TOKEN}"
)

PAYLOAD = {
    "mode": "hiring_intent_leads",
    "titleKeywords": "Engineer, Security, Platform",
    "staleMinDays": 45,
    "maxDaysOpen": 180,
    "minOpenJobs": 2,
    "atsPlatforms": ["greenhouse", "ashby", "lever"],
    "onlyWithContacts": True,
    "outputFormat": "compact_mcp",
    "maxItems": 10,
}


def main() -> None:
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(PAYLOAD).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        leads = json.loads(resp.read().decode("utf-8"))

    for row in leads:
        sig = row.get("hiring_intent_signal") or {}
        print(
            f"{row.get('domain'):<22} | email={str(row.get('best_email')):<28} | "
            f"mail_grade={row.get('mail_security_grade')} | techs={row.get('tech_count', 0):>2} | "
            f"stuck_jobs={sig.get('matched_jobs_count')} ({sig.get('ats_platform')})"
        )


if __name__ == "__main__":
    main()
