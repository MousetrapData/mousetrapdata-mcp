#!/usr/bin/env python3
"""
Example 02: eBay Sold Comps, Best-Offer Truth Filter & UPC Batch Valuation (Product #2)
=======================================================================================
Queries confirmed US eBay sold comps while separating crossed-out Best-Offer
ceilings (`exactPricesOnly=True`), trimming 1.5x IQR lot/accessory outliers,
and returning landed clearing prices (`item + shipping`), 90-day sell-through %,
and net-of-fee dealer buy targets.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/02_ebay_upc_batch_margin_pricer.py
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
    "mousetrapdata~ebay-listings-sold-comps/"
    "run-sync-get-dataset-items"
)

PAYLOAD = {
    "mode": "sold_comps",
    "query": "Sony WH-1000XM5",
    "marketplace": "EBAY_US",
    "exactPricesOnly": True,
    "excludeOutliers": True,
    "includeSellThrough": True,
    "outputFormat": "standard",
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
        with urllib.request.urlopen(req, timeout=120) as resp:
            comps = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        sys.exit(f"Apify HTTP {err.code}: {err.read().decode('utf-8', 'replace')[:300]}")

    prices = sorted(float(c["total_landed_price"]) for c in comps if c.get("total_landed_price") is not None)
    median_landed = round(statistics.median(prices), 2) if prices else 0.0
    sell_through = comps[0].get("query_sell_through_pct") if comps else None
    net_after_fees = round(median_landed * 0.8675, 2)
    max_buy_70pct = round(net_after_fees * 0.70, 2)

    print(f"Query                : {PAYLOAD['query']} ({PAYLOAD['marketplace']})")
    print(f"Verified Exact Comps : {len(prices)}")
    print(f"Median Landed Price  : ${median_landed:.2f}")
    print(f"90-Day Sell-Through  : {sell_through if sell_through is not None else 'N/A'}%")
    print(f"Net After 13.25% Fee : ${net_after_fees:.2f} | 70% Dealer Max-Buy: ${max_buy_70pct:.2f}")


if __name__ == "__main__":
    main()
