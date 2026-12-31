#!/usr/bin/env python3
"""
Example 04: Google Hotels Multi-OTA Rate-Parity Audit -> Direct Hotel Contact Enricher (Products #5 + #3)
========================================================================================================
Audits Official Direct hotel rates against 30+ OTAs (`Booking.com`, `Expedia`,
`Hotels.com`, `Agoda`, `Priceline`, `Vio.com`, `Super.com`, and `KAYAK`), flags
properties suffering an OTA undercut (`is_parity_violation=True`) alongside
mandatory resort-fee percentages (`hidden_fee_pct`), and automatically enriches
each undercut hotel's `official_domain` with verified contacts and tech stack.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/04_google_hotels_ota_rate_parity_to_hotel_contacts.py
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

TOKEN = os.environ.get("APIFY_API_TOKEN", "").strip()
HOTELS_ENDPOINT = (
    "https://api.apify.com/v2/acts/"
    "mousetrapdata~google-hotels-ota-rate-parity-scraper/"
    "run-sync-get-dataset-items"
)
LEADS_ENDPOINT = (
    "https://api.apify.com/v2/acts/"
    "mousetrapdata~website-email-contact-tech-stack-scraper/"
    "run-sync-get-dataset-items"
)


def call_actor(endpoint: str, payload: dict) -> list[dict]:
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        sys.exit(f"Apify HTTP {err.code}: {err.read().decode('utf-8', 'replace')[:300]}")


def main() -> None:
    if not TOKEN:
        sys.exit("Set APIFY_API_TOKEN first (free $5/mo starter credit at https://console.apify.com/settings/integrations).")

    hotels = call_actor(
        HOTELS_ENDPOINT,
        {
            "mode": "rate_parity_audit",
            "query": "hotels in Boston MA",
            "maxProperties": 6,
            "outputFormat": "compact_mcp",
            "maxItems": 6,
        },
    )
    print(f"Step 1 — Audited {len(hotels)} properties across 30+ OTA channels:\n")
    undercut_domains: list[str] = []
    for h in hotels:
        dom = str(h.get("official_domain") or "").strip()
        viol = bool(h.get("is_parity_violation"))
        if viol and dom and dom not in undercut_domains:
            undercut_domains.append(dom)
        print(
            f"  * {str(h.get('hotel_name') or '')[:36]:<36} | Direct=${str(h.get('official_all_in_nightly') or '-'):<7} "
            f"| LowestOTA={str(h.get('lowest_ota_provider') or '-'):<14} (${str(h.get('lowest_ota_all_in_nightly') or '-'):<7}) "
            f"| Fee%={str(h.get('hidden_fee_pct') or 0):<5}% | Status={h.get('parity_status')}"
        )

    if not undercut_domains:
        undercut_domains = [str(h["official_domain"]).strip() for h in hotels if h.get("official_domain")][:3]

    if undercut_domains:
        print(f"\nStep 2 — Enriching {len(undercut_domains)} direct hotel domain(s): {undercut_domains}\n")
        contacts = call_actor(
            LEADS_ENDPOINT,
            {
                "mode": "enrich_domains",
                "domains": undercut_domains[:5],
                "maxPagesPerDomain": 4,
                "outputFormat": "compact_mcp",
                "maxItems": 5,
            },
        )
        for c in contacts:
            print(
                f"  -> {str(c.get('domain') or ''):<24} | best_email={str(c.get('best_email') or '-'):<30} "
                f"| phone={str(c.get('best_phone') or '-'):<16} | mail_provider={c.get('mail_provider')}"
            )


if __name__ == "__main__":
    main()
