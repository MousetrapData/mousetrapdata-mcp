#!/usr/bin/env python3
"""
Example 01: Zero-URL Hiring-Intent B2B Lead Generator (Products #1 + #3)
========================================================================
Finds companies with engineering, data, or security roles stuck open 45-180 days
across 30,200+ direct employer ATS portals and enriches their corporate domains
with verified contact emails (Cloudflare `data-cfemail` decoded), E.164 phones,
DNS MX/SPF/DMARC security grades, and 230 categorized tech-stack tags in one call.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/01_hiring_intent_b2b_leads.py
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

TOKEN = os.environ.get("APIFY_API_TOKEN", "").strip()
ENDPOINT = (
    "https://api.apify.com/v2/acts/"
    "mousetrapdata~website-email-contact-tech-stack-scraper/"
    "run-sync-get-dataset-items"
)

PAYLOAD = {
    "mode": "hiring_intent_leads",
    "titleKeywords": "Engineer, Security, Platform",
    "staleMinDays": 45,
    "maxDaysOpen": 180,
    "minOpenJobs": 2,
    "atsPlatforms": ["greenhouse", "ashby", "lever"],
    "onlyWithContacts": True,
    "requireValidMx": True,
    "outputFormat": "compact_mcp",
    "maxItems": 10,
}


def main() -> None:
    if not TOKEN:
        sys.exit("Set APIFY_API_TOKEN first (free $5/mo starter credit at https://console.apify.com/settings/integrations).")

    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(PAYLOAD).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            leads = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        sys.exit(f"Apify HTTP {err.code}: {err.read().decode('utf-8', 'replace')[:300]}")

    print(f"Returned {len(leads)} MX-verified hiring-intent company leads:\n")
    for row in leads:
        sig = row.get("hiring_intent_signal") or {}
        print(
            f"{str(row.get('domain') or ''):<24} | email={str(row.get('best_email') or '-'):<30} | "
            f"mail_grade={str(row.get('mail_security_grade') or '-'):<3} | techs={int(row.get('tech_count') or 0):>2} | "
            f"stuck_jobs={sig.get('matched_jobs_count', row.get('ats_open_jobs_count', 0))} ({sig.get('ats_platform') or row.get('ats_platform') or 'multi-ats'})"
        )


if __name__ == "__main__":
    main()
