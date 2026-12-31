<!-- mcp-name: io.github.MousetrapData/mousetrapdata-mcp -->
# MousetrapData — 5-Engine Remote MCP Server, Google Colab Cookbook & n8n Automation Hub

[![License: MIT](https://img.shields.io/badge/License-MIT-10B981.svg)](./LICENSE)
[![Transport: Streamable HTTP](https://img.shields.io/badge/MCP-Streamable%20HTTP-38BDF8.svg)](https://mousetrapdata.com/.well-known/mcp.json)
[![Footprint: 128 MB Keyless](https://img.shields.io/badge/Runtime-128%20MB%20Keyless-0EA5E9.svg)](https://apify.com/mousetrapdata)
[![n8n Workflows: 4 Templates](https://img.shields.io/badge/n8n-4%20Ready%20Workflows-EA4B71.svg)](#quickstart-3--import-ready-n8n-automation-workflows)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/mousetrapdata/mousetrapdata-mcp)

Connect Claude Desktop, Claude Code, Cursor, ChatGPT Connectors, OpenAI Codex CLI, LangGraph, n8n, Google Colab, and Python or TypeScript pipelines to **5 synchronous, keyless `128 MB` web and market data engines** built by **[MousetrapData](https://mousetrapdata.com)**:

| Engine | Hosted Remote MCP / Store Slug | Latency & Footprint | Rate (Compute Incl.) | What It Returns |
| :--- | :--- | :--- | :--- | :--- |
| **1. Multi-ATS Jobs & Hiring Signals (24 ATS)** | [`mousetrapdata/multi-ats-career-site-job-scraper`](https://apify.com/mousetrapdata/multi-ats-career-site-job-scraper) | `~5–8s` (`128 MB`) | `$1.68–$2.40 / 1K` | `1.48M+` direct employer jobs, `343k+` annualized salaries, `45–180d` stuck-requisition leads, and lifecycle events across `30,200+` portals (0 URLs needed). |
| **2. eBay Sold Comps & Sell-Through (13 Sites)** | [`mousetrapdata/ebay-listings-sold-comps`](https://apify.com/mousetrapdata/ebay-listings-sold-comps) | `~2–5s` / `<150 ms` cached (`128 MB`) | `$0.89–$1.29 / 1K` | Confirmed US sold comps (`10,200+` indexed), 50-UPC/ISBN batches, 13-site supply, Best-Offer ceiling separation (`price_is_exact`), and `$0` 90d sell-through / margin summary. |
| **3. Website Email, Contact & Tech Stack API** | [`mousetrapdata/website-email-contact-tech-stack-scraper`](https://apify.com/mousetrapdata/website-email-contact-tech-stack-scraper) | `~1–6s` / `<100 ms` cached (`128 MB`) | `$0.89–$1.29 / 1K` *($0 dead sites)* | 1 deduplicated row/domain: ranked emails (Cloudflare `data-cfemail` decoded), E.164 phones, 15 socials, DNS `MX/SPF/DMARC` grades, `230` tech tags, and 0-URL hiring leads. |
| **4. Sportsbook Odds, Props & Prediction Markets** | [`mousetrapdata/sportsbook-odds-player-props-prediction-markets`](https://apify.com/mousetrapdata/sportsbook-odds-player-props-prediction-markets) | `~2–6s` / `<50 ms` cached (`128 MB`) | `$0.99–$1.49 / 1K` | Pure Vegas lines, `5,000+` multi-book player props, 19-league official injuries, `Kalshi / Polymarket / Novig` order books, Power De-Vig, CLV, and fee-adjusted dislocations. |
| **5. Google Hotels & Multi-OTA Rate Parity** | [`mousetrapdata/google-hotels-ota-rate-parity-scraper`](https://apify.com/mousetrapdata/google-hotels-ota-rate-parity-scraper) | `~2–7s` / `<50 ms` cached (`128 MB`) | `$1.29–$1.95 / 1K` | Official Direct hotel rates vs. `30+` OTAs (`Booking.com`, `Expedia`, `Hotels.com`, `Agoda`, `Priceline`, `Vio.com`, `Super.com`, and `KAYAK`), mandatory resort-fee `hidden_fee_pct`, undercut flags, 7–60d lead-time curves, and verified direct hotel domains. |

> **Free Starter Tier:** All 5 tools run under `Limited permissions` with **no third-party SaaS or exchange API keys required**, and are eligible for Apify's free `$5/month` starter credit (~2,080 to ~3,875 records/month free).

---

## Quickstart 1 — 1-Click Interactive Google Colab Notebooks

Run live queries, `pandas` aggregations, and `matplotlib` pricing distributions in your browser with zero local setup:

| Interactive Notebook | Verticals Covered | Launch in Browser |
| :--- | :--- | :--- |
| **[`01_ebay_sold_comps_and_barcode_arbitrage.ipynb`](./notebooks/01_ebay_sold_comps_and_barcode_arbitrage.ipynb)** | Exact US eBay sold comps (`price_is_exact`), 90d sell-through %, clearing-price histogram, and multi-UPC `batch_identifiers` dealer max-buy table. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MousetrapData/mousetrapdata-mcp/blob/main/notebooks/01_ebay_sold_comps_and_barcode_arbitrage.ipynb) |
| **[`02_zero_url_hiring_signals_to_b2b_leads.ipynb`](./notebooks/02_zero_url_hiring_signals_to_b2b_leads.ipynb)** | Zero-URL `45–180d` stuck ATS requisitions enriched with corporate emails, phones, `MX/SPF/DMARC` grades, `230` tech tags, and CSV export. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MousetrapData/mousetrapdata-mcp/blob/main/notebooks/02_zero_url_hiring_signals_to_b2b_leads.ipynb) |
| **[`03_google_hotels_ota_parity_and_sports_dislocations.ipynb`](./notebooks/03_google_hotels_ota_parity_and_sports_dislocations.ipynb)** | Google Hotels `30+` OTA rate-parity undercut & resort-fee audit plus Sportsbook vs. `Kalshi / Polymarket / Novig` fee-adjusted dislocations. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MousetrapData/mousetrapdata-mcp/blob/main/notebooks/03_google_hotels_ota_parity_and_sports_dislocations.ipynb) |

---

## Quickstart 2 — Connect All 5 Tools via Hosted MCP (Streamable HTTP)

### Option A: Zero-Token OAuth URL (Claude.ai, Claude Desktop, ChatGPT Custom Connectors)
Paste the unified Streamable HTTP URL below into **Settings → Connectors → Add Custom Connector** and sign in via OAuth when prompted:

```text
https://mcp.apify.com/?tools=mousetrapdata/multi-ats-career-site-job-scraper,mousetrapdata/ebay-listings-sold-comps,mousetrapdata/website-email-contact-tech-stack-scraper,mousetrapdata/sportsbook-odds-player-props-prediction-markets,mousetrapdata/google-hotels-ota-rate-parity-scraper
```

*(Want only one vertical tool in your agent's context window? Pass a single slug such as `https://mcp.apify.com/?tools=mousetrapdata/ebay-listings-sold-comps` or `https://mcp.apify.com/?tools=mousetrapdata/google-hotels-ota-rate-parity-scraper`.)*

### Option B: `.mcp.json` / `claude_desktop_config.json` / Cursor (`Bearer` Token)
```json
{
  "mcpServers": {
    "mousetrapdata": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=mousetrapdata/multi-ats-career-site-job-scraper,mousetrapdata/ebay-listings-sold-comps,mousetrapdata/website-email-contact-tech-stack-scraper,mousetrapdata/sportsbook-odds-player-props-prediction-markets,mousetrapdata/google-hotels-ota-rate-parity-scraper",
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
url = "https://mcp.apify.com/?tools=mousetrapdata/multi-ats-career-site-job-scraper,mousetrapdata/ebay-listings-sold-comps,mousetrapdata/website-email-contact-tech-stack-scraper,mousetrapdata/sportsbook-odds-player-props-prediction-markets,mousetrapdata/google-hotels-ota-rate-parity-scraper"
bearer_token_env_var = "APIFY_API_TOKEN"
```

> **Token-Lean Agent Tip:** Pass `"outputFormat": "compact_mcp"` in tool arguments to strip null fields and verbose arrays for fast, low-token LLM responses.

---

## Quickstart 3 — Import-Ready n8n Automation Workflows

Every workflow below uses the verified **`@apify/n8n-nodes-apify`** node (`Run actor and get dataset`), includes a centralized parameter node plus canvas setup notes, and contains zero hardcoded credentials:

| n8n Workflow JSON | Schedule & Logic | Actors Used |
| :--- | :--- | :--- |
| **[`workflows/01_n8n_creator_hub_ebay_barcode_sold_comps_arbitrage.json`](./workflows/01_n8n_creator_hub_ebay_barcode_sold_comps_arbitrage.json)** | Daily `UPC / EAN / ISBN / MPN` batch scanner computing exact landed clearing medians, 90-day sell-through %, net payout after 13.25% fees, and 70% dealer max-buy alerts. | `ebay-listings-sold-comps` |
| **[`workflows/02_n8n_creator_hub_hotel_ota_parity_undercut_b2b_leads.json`](./workflows/02_n8n_creator_hub_hotel_ota_parity_undercut_b2b_leads.json)** | Two-Actor hospitality pipeline auditing Official Direct rates vs. `30+` OTAs, filtering active `is_parity_violation` undercuts, and enriching each hotel's `official_domain` with verified contacts and booking tech. | `google-hotels-ota-rate-parity-scraper` → `website-email-contact-tech-stack-scraper` |
| **[`workflows/n8n_stale_jobs_to_enriched_leads.json`](./workflows/n8n_stale_jobs_to_enriched_leads.json)** | Daily zero-URL outbound pipeline converting `45–180d` stuck employer ATS job postings into MX-verified corporate leads with 500-domain rolling deduplication. | `website-email-contact-tech-stack-scraper` (`hiring_intent_leads`) |
| **[`workflows/04_n8n_creator_hub_multi_ats_jobs_salary_tracker.json`](./workflows/04_n8n_creator_hub_multi_ats_jobs_salary_tracker.json)** | Daily zero-URL job & compensation watch across `24` direct employer ATS platforms (`<=7d` postings), computing batch `p25 / median / p75` annualized salary bands with 1,000-job rolling `job_uid` deduplication. | `multi-ats-career-site-job-scraper` (`search_jobs`) |

---

## Quickstart 4 — Zero-Dependency Python & TypeScript Scripts

- **[`examples/01_hiring_intent_b2b_leads.py`](./examples/01_hiring_intent_b2b_leads.py)** — Discovers employers with `45–180d` stuck Greenhouse, Ashby, and Lever roles and enriches verified emails, DNS `MX/SPF/DMARC` grades, and `230` tech-stack tags with zero input URLs.
- **[`examples/02_ebay_upc_batch_margin_pricer.py`](./examples/02_ebay_upc_batch_margin_pricer.py)** — Pulls confirmed exact US eBay sold comps (`exactPricesOnly=True`, `excludeOutliers=True`) and computes landed clearing medians, 90-day sell-through %, and net-of-fee dealer buy targets.
- **[`examples/03_sportsbook_vs_prediction_markets_scanner.py`](./examples/03_sportsbook_vs_prediction_markets_scanner.py)** — Compares live Vegas sportsbook moneylines (`DraftKings`, `BetRivers`, `FanDuel`) against `Kalshi`, `Polymarket`, and `Novig` order books with fee-adjusted `$1.00`-payout spread math.
- **[`examples/04_google_hotels_ota_rate_parity_to_hotel_contacts.py`](./examples/04_google_hotels_ota_rate_parity_to_hotel_contacts.py)** — Audits Official Direct hotel rates against `30+` OTAs and chains undercut `official_domain` properties directly into website contact and tech-stack enrichment.
- **[`examples/05_multi_ats_salary_and_lifecycle_benchmark.py`](./examples/05_multi_ats_salary_and_lifecycle_benchmark.py)** — Queries `343k+` annualized salary disclosures across `24` direct employer ATS platforms (`Workday`, `Oracle Cloud`, `SmartRecruiters`, `Greenhouse`, `Ashby`, `Lever`, and 18 more) with zero career-site URLs.
- **[`examples/typescript/quickstart_all_5_engines.mjs`](./examples/typescript/quickstart_all_5_engines.mjs)** — Node.js 18+ / TypeScript ESM runner calling `eBay Sold Comps`, `Google Hotels Rate Parity`, and `Multi-ATS Jobs` via native `fetch`.

---

## Documentation & Machine-Readable Discovery

- **Studio Website & Interactive Pricing Calculators:** [https://mousetrapdata.com/](https://mousetrapdata.com/) · [https://mousetrapdata.com/pricing/](https://mousetrapdata.com/pricing/)
- **LLM Context Index (`/llms.txt`):** [https://mousetrapdata.com/llms.txt](https://mousetrapdata.com/llms.txt)
- **Remote MCP Manifest (`/.well-known/mcp.json`):** [https://mousetrapdata.com/.well-known/mcp.json](https://mousetrapdata.com/.well-known/mcp.json)
- **Agent Resource Discovery (`/.well-known/ard.json`):** [https://mousetrapdata.com/.well-known/ard.json](https://mousetrapdata.com/.well-known/ard.json)
- **Public MCP Directories:** [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=mousetrapdata) · [mcpservers.org](https://mcpservers.org/servers/mousetrapdata/mousetrapdata-mcp) · [Glama](https://glama.ai/mcp/connectors/io.github.MousetrapData/mousetrapdata-mcp)
- **Custom Enterprise Feeds & Historical Archives:** `support@mousetrapdata.com`
