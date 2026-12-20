#!/usr/bin/env python3
"""
Example 03: Sportsbook vs. Kalshi & Polymarket Cross-Venue Dislocation Monitor
==============================================================================
Compares live Vegas sportsbook moneylines (`DraftKings`, `BetRivers`) against
`Kalshi`, `Polymarket`, and `Novig` order books on the same matchup, outputting
de-vigged consensus fair probabilities and fee-adjusted cost per $1.00 payout.

Usage:
    set APIFY_API_TOKEN=apify_api_...
    python examples/03_sportsbook_vs_prediction_markets_scanner.py
"""

from __future__ import annotations

import json
import os
import urllib.request

TOKEN = os.environ.get("APIFY_API_TOKEN", "YOUR_APIFY_API_TOKEN")
ENDPOINT = (
    "https://api.apify.com/v2/acts/"
    "mousetrapdata~sportsbook-odds-player-props-prediction-markets/"
    f"run-sync-get-dataset-items?token={TOKEN}"
)

PAYLOAD = {
    "mode": "cross_venue_dislocations",
    "leagues": ["NFL", "NBA", "NHL", "NCAAB"],
    "daysAhead": 2,
    "outputFormat": "compact_mcp",
    "maxItems": 20,
}


def main() -> None:
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(PAYLOAD).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        pairs = json.loads(resp.read().decode("utf-8"))

    for p in pairs[:10]:
        print(
            f"[{p.get('league'):<5}] {str(p.get('matchup'))[:34]:<34} "
            f"({p.get('venues_compared_count')} venues) | "
            f"Away={p.get('best_away_venue')}[{p.get('best_away_raw_quote')}] + "
            f"Home={p.get('best_home_venue')}[{p.get('best_home_raw_quote')}] -> "
            f"FeeAdj=${p.get('fee_adj_combined_cost'):.4f} ({p.get('net_dislocation_bps'):+d} bps)"
        )


if __name__ == "__main__":
    main()
