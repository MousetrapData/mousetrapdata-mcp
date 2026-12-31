#!/usr/bin/env python3
"""
Example 03: Sportsbook vs. Kalshi & Polymarket Cross-Venue Dislocation Monitor (Product #4)
===========================================================================================
Compares live Vegas sportsbook moneylines (`DraftKings`, `BetRivers`, `FanDuel`)
against `Kalshi`, `Polymarket`, and `Novig` order books on the same matchup,
outputting Power De-Vig consensus fair probabilities and fee-adjusted cost per
$1.00 payout across 19 sports leagues.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/03_sportsbook_vs_prediction_markets_scanner.py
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
    "mousetrapdata~sportsbook-odds-player-props-prediction-markets/"
    "run-sync-get-dataset-items"
)

PAYLOAD = {
    "mode": "cross_venue_dislocations",
    "leagues": ["NFL", "NBA", "NHL", "NCAAB"],
    "daysAhead": 2,
    "outputFormat": "compact_mcp",
    "maxItems": 20,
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
            pairs = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        sys.exit(f"Apify HTTP {err.code}: {err.read().decode('utf-8', 'replace')[:300]}")

    print(f"Scanned {len(pairs)} cross-venue sportsbook vs. prediction-market matchups:\n")
    for p in pairs[:12]:
        fee_cost = float(p.get("fee_adj_combined_cost") or 0.0)
        bps = int(p.get("net_dislocation_bps") or 0)
        print(
            f"[{str(p.get('league') or ''):<5}] {str(p.get('matchup') or '')[:34]:<34} "
            f"({p.get('venues_compared_count', 0)} venues) | "
            f"Away={p.get('best_away_venue')}[{p.get('best_away_raw_quote')}] + "
            f"Home={p.get('best_home_venue')}[{p.get('best_home_raw_quote')}] -> "
            f"FeeAdj=${fee_cost:.4f} ({bps:+d} bps)"
        )


if __name__ == "__main__":
    main()
