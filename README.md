# MousetrapData — Remote MCP Servers & Python / n8n Starter Kit

[![License: MIT](https://img.shields.io/badge/License-MIT-10B981.svg)](./LICENSE)
[![Transport: Streamable HTTP](https://img.shields.io/badge/MCP-Streamable%20HTTP-38BDF8.svg)](https://mousetrapdata.com/.well-known/mcp.json)
[![Footprint: 128 MB Keyless](https://img.shields.io/badge/Runtime-128%20MB%20Keyless-0EA5E9.svg)](https://apify.com/mousetrapdata)

Connect Claude Desktop, Claude Code, Cursor, ChatGPT Connectors, OpenAI Codex CLI, LangGraph, n8n, and Python pipelines to **4 synchronous, keyless `128 MB` web & market data engines** built by **[MousetrapData](https://mousetrapdata.com)**:

| Engine | Hosted Remote MCP / Store Slug | Latency & Footprint | Rate (Compute Incl.) | What It Returns |
| :--- | :--- | :--- | :--- | :--- |
| **1. Multi-ATS Jobs & Hiring Signals (24 ATS)** | [`mousetrapdata/multi-ats-career-site-job-scraper`](https://apify.com/mousetrapdata/multi-ats-career-site-job-scraper) | `~5–8s` (`128 MB`) | `$1.68–$2.40 / 1K` | `1.47M+` direct employer jobs, `340k+` annualized salaries, `45–180d` stuck-req leads & lifecycle events across `30,200+` portals (0 URLs needed). |
| **2. eBay Sold Comps & Sell-Through (13 Sites)** | [`mousetrapdata/ebay-listings-sold-comps`](https://apify.com/mousetrapdata/ebay-listings-sold-comps) | `~2–5s` / `<150 ms` cached (`128 MB`) | `$0.89–$1.29 / 1K` | Confirmed US sold comps, 50-UPC/ISBN batches, 13-site supply, Best-Offer ceiling separation (`price_is_exact`) & `$0` 90d sell-through / margin summary. |
| **3. Website Email, Contact & Tech Stack API** | [`mousetrapdata/website-email-contact-tech-stack-scraper`](https://apify.com/mousetrapdata/website-email-contact-tech-stack-scraper) | `~1–6s` / `<100 ms` cached (`128 MB`) | `$0.89–$1.29 / 1K` *($0 dead sites)* | 1 deduplicated row/domain: ranked emails (Cloudflare `cfemail` decoded), E.164 phones, 15 socials, DNS `MX/SPF/DMARC` grades, `230+` tech tags & 0-URL hiring leads. |
| **4. Sportsbook Odds, Props & Prediction Markets** | [`mousetrapdata/sportsbook-odds-player-props-prediction-markets`](https://apify.com/mousetrapdata/sportsbook-odds-player-props-prediction-markets) | `~2–6s` / `<50 ms` cached (`128 MB`) | `$0.99–$1.49 / 1K` | Pure Vegas lines, `5,000+` multi-book player props, 19-league official injuries, `Kalshi / Polymarket / Novig` order books (`gameday_first`), Power De-Vig, CLV & fee-adjusted dislocations. |

> **Free Starter Tier:** All 4 tools run under `Limited permissions` with **zero third-party SaaS/exchange API keys required**, and are eligible for Apify's free `$5/month` starter credit (~2,080 to ~3,875 records/month free).

---

## Quickstart 1 — Connect All 4 Tools via Hosted MCP (Streamable HTTP)

### Option A: Zero-Token OAuth URL (Claude.ai, Claude Desktop, ChatGPT Custom Connectors)
Paste the unified Streamable HTTP URL below into **Settings → Connectors → Add Custom Connector** and sign in via OAuth when prompted:

```text
https://mcp.apify.com/?tools=mousetrapdata/multi-ats-career-site-job-scraper,mousetrapdata/ebay-listings-sold-comps,mousetrapdata/website-email-contact-tech-stack-scraper,mousetrapdata/sportsbook-odds-player-props-prediction-markets
```

*(Want only one vertical tool in your agent's context window? Pass a single slug such as `https://mcp.apify.com/?tools=mousetrapdata/sportsbook-odds-player-props-prediction-markets`.)*

### Option B: `.mcp.json` / `claude_desktop_config.json` / Cursor (`Bearer` Token)
```json
{
  "mcpServers": {
    "mousetrapdata": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=mousetrapdata/multi-ats-career-site-job-scraper,mousetrapdata/ebay-listings-sold-comps,mousetrapdata/website-email-contact-tech-stack-scraper,mousetrapdata/sportsbook-odds-player-props-prediction-markets",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### Option C: OpenAI Codex CLI (`~/.codex/config.toml`)
```toml
[mcp_servers.mousetrapdata]
url = "https://mcp.apify.com/?tools=mousetrapdata/multi-ats-career-site-job-scraper,mousetrapdata/ebay-listings-sold-comps,mousetrapdata/website-email-contact-tech-stack-scraper,mousetrapdata/sportsbook-odds-player-props-prediction-markets"
bearer_token_env_var = "APIFY_API_TOKEN"
```

> **Token-Lean Agent Tip:** Pass `"outputFormat": "compact_mcp"` in tool arguments to strip null fields and verbose arrays for fast, low-token LLM responses.

---

## Quickstart 2 — Ready-to-Run Python & n8n Pipelines in This Repo

- **[`examples/01_hiring_intent_b2b_leads.py`](./examples/01_hiring_intent_b2b_leads.py)** — Discovers employers with `45–180d` stuck Greenhouse/Ashby/Lever engineering roles and enriches verified corporate emails, DNS `MX/SPF/DMARC` grades, and `230+` tech-stack tags with zero input URLs.
- **[`examples/02_ebay_upc_batch_margin_pricer.py`](./examples/02_ebay_upc_batch_margin_pricer.py)** — Pulls confirmed exact US eBay sold comps (`exactPricesOnly=True`, `excludeOutliers=True`) and computes landed clearing medians plus net-of-fee resale targets.
- **[`examples/03_sportsbook_vs_prediction_markets_scanner.py`](./examples/03_sportsbook_vs_prediction_markets_scanner.py)** — Compares live Vegas sportsbook moneylines (`DraftKings`, `BetRivers`) against `Kalshi`, `Polymarket`, and `Novig` order books with fee-adjusted `$1.00`-payout spread math.
- **[`workflows/n8n_stale_jobs_to_enriched_leads.json`](./workflows/n8n_stale_jobs_to_enriched_leads.json)** — Importable n8n daily schedule workflow turning stuck ATS requisitions into MX-verified outbound leads.

---

## Documentation & Machine-Readable Discovery

- **Studio Website & Interactive Pricing Calculators:** [https://mousetrapdata.com/](https://mousetrapdata.com/) · [https://mousetrapdata.com/pricing/](https://mousetrapdata.com/pricing/)
- **LLM Context Index (`/llms.txt`):** [https://mousetrapdata.com/llms.txt](https://mousetrapdata.com/llms.txt)
- **Remote MCP Manifest (`/.well-known/mcp.json`):** [https://mousetrapdata.com/.well-known/mcp.json](https://mousetrapdata.com/.well-known/mcp.json)
- **Custom Enterprise Feeds & Historical Archives:** `support@mousetrapdata.com`
