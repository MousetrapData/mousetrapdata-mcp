#!/usr/bin/env node
/**
 * MousetrapData — Zero-Dependency Node.js 18+ / TypeScript ESM Quickstart (All 5 Engines)
 * =======================================================================================
 * Runs any of the 5 synchronous 128 MB MousetrapData Actors via standard `fetch`
 * with `outputFormat: "compact_mcp"` for token-lean AI agent and backend pipelines.
 *
 * Usage:
 *   export APIFY_API_TOKEN="apify_api_..."
 *   node examples/typescript/quickstart_all_5_engines.mjs
 */

const TOKEN = (process.env.APIFY_API_TOKEN || "").trim();
if (!TOKEN) {
  console.error("Set APIFY_API_TOKEN first (free $5/mo credit at https://console.apify.com/settings/integrations).");
  process.exit(1);
}

async function runMousetrapActor(actorSlug, inputPayload) {
  const url = `https://api.apify.com/v2/acts/${actorSlug.replace("/", "~")}/run-sync-get-dataset-items`;
  const res = await fetch(url, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${TOKEN}`,
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify(inputPayload),
  });
  if (!res.ok) {
    const body = await res.text();
    throw new Error(`HTTP ${res.status} on ${actorSlug}: ${body.slice(0, 240)}`);
  }
  return await res.json();
}

async function main() {
  // 1. eBay Sold Comps & 90-Day Sell-Through (13 Global Marketplaces)
  const ebayComps = await runMousetrapActor("mousetrapdata/ebay-listings-sold-comps", {
    mode: "sold_comps",
    query: "2023 Prizm Victor Wembanyama #136 PSA 10",
    marketplace: "EBAY_US",
    exactPricesOnly: true,
    excludeOutliers: true,
    outputFormat: "compact_mcp",
    maxItems: 5,
  });
  console.log(`[1/3] eBay Sold Comps returned ${ebayComps.length} exact slab comps. Sample:`, ebayComps[0]);

  // 2. Google Hotels & 30+ OTA Rate-Parity Auditor
  const hotels = await runMousetrapActor("mousetrapdata/google-hotels-ota-rate-parity-scraper", {
    mode: "rate_parity_audit",
    query: "hotels in New York NY",
    maxProperties: 3,
    outputFormat: "compact_mcp",
    maxItems: 3,
  });
  console.log(`[2/3] Google Hotels returned ${hotels.length} audited properties. Sample:`, hotels[0]);

  // 3. Multi-ATS Direct Employer Career Site Jobs (24 ATS Platforms)
  const jobs = await runMousetrapActor("mousetrapdata/multi-ats-career-site-job-scraper", {
    mode: "search_jobs",
    query: "software engineer",
    searchScope: "focused",
    hasSalaryOnly: true,
    maxJobsPerCompany: 2,
    outputFormat: "compact_mcp",
    maxItems: 5,
  });
  console.log(`[3/3] Multi-ATS Jobs returned ${jobs.length} salaried postings. Sample:`, jobs[0]);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
