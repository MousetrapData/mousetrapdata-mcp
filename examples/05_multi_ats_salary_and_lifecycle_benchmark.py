#!/usr/bin/env python3
"""
Example 05: Multi-ATS Salary Benchmark & Hard-to-Fill Requisition Scanner (Product #1)
======================================================================================
Queries 1.48M+ direct-from-employer active job postings and 343k+ annualized
salary disclosures across 24 ATS platforms (`Workday`, `Oracle Cloud`,
`SmartRecruiters`, `Greenhouse`, `Ashby`, `Lever`, `Eightfold`, `Personio`,
`Teamtailor`, `Rippling`, and 14 more) with zero career-site URLs required.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/05_multi_ats_salary_and_lifecycle_benchmark.py
"""

from __future__ import annotations

import json
import os
import statistics
import sys
import urllib.error
import urllib.request

TOKEN = os.environ.get("APIFY_API_TOKEN", "").strip()
ENDPOINT = (
    "https://api.apify.com/v2/acts/"
    "mousetrapdata~multi-ats-career-site-job-scraper/"
    "run-sync-get-dataset-items"
)

PAYLOAD = {
    "mode": "search_jobs",
    "query": "machine learning engineer",
    "searchScope": "focused",
    "hasSalaryOnly": True,
    "maxJobsPerCompany": 3,
    "outputFormat": "compact_mcp",
    "maxItems": 25,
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
        with urllib.request.urlopen(req, timeout=95) as resp:
            jobs = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        sys.exit(f"Apify HTTP {err.code}: {err.read().decode('utf-8', 'replace')[:300]}")

    mids = [
        (float(j["salary_annual_min"]) + float(j["salary_annual_max"])) / 2.0
        for j in jobs
        if j.get("salary_annual_min") and j.get("salary_annual_max")
    ]
    med_mid = round(statistics.median(mids)) if mids else 0
    print(f"Matched {len(jobs)} salaried roles | Median Annualized Midpoint: ${med_mid:,}\n")
    for j in jobs[:10]:
        print(
            f"  [{str(j.get('ats_platform') or ''):<12}] {str(j.get('company_name') or '')[:20]:<20} | "
            f"{str(j.get('title') or '')[:36]:<36} | {str(j.get('salary_display') or '-'):<22} | "
            f"open={j.get('days_open', 0)}d"
        )


if __name__ == "__main__":
    main()
