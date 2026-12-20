#!/usr/bin/env python3
"""
Example 02: eBay Sold Comps, Best-Offer Truth Filter & UPC Batch Valuation
==========================================================================
Queries confirmed US eBay sold comps while separating crossed-out Best-Offer
ceilings (`exactPricesOnly=True`), trimming 1.5x IQR lot/accessory outliers,
and returning landed clearing prices (`item + shipping`) plus 90-day sell-through.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/02_ebay_upc_batch_margin_pricer.py
"""

from __future__ import annotations

import json
import os
import urllib.request

TOKEN = os.environ.get("APIFY_API_TOKEN", "YOUR_APIFY_API_TOKEN")
ENDPOINT = (
    "https://api.apify.com/v2/acts/"
    "mousetrapdata~ebay-listings-sold-comps/"
    f"run-sync-get-dataset-items?token={TOKEN}"
)

PAYLOAD = {
    "mode": "sold_comps",
    "query": "Sony WH-1000XM5",
    "marketplace": "EBAY_US",
    "exactPricesOnly": True,
    "excludeOutliers": True,
    "includeSellThrough": True,
    "outputFormat": "compact_mcp",
    "maxItems": 25,
}


def main() -> None:
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(PAYLOAD).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        comps = json.loads(resp.read().decode("utf-8"))

    prices = [float(c["total_landed_price"]) for c in comps if c.get("total_landed_price") is not None]
    prices.sort()
    median_landed = prices[len(prices) // 2] if prices else 0.0
    net_after_fees = round(median_landed * 0.8675, 2)
    max_buy_70pct = round(net_after_fees * 0.70, 2)

    print(f"Verified Exact Comps : {len(prices)}")
    print(f"Median Landed Price  : ${median_landed:.2f}")
    print(f"Net After 13.25% Fee : ${net_after_fees:.2f} | 70% Target Max Buy: ${max_buy_70pct:.2f}")


if __name__ == "__main__":
    main()
