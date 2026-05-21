/**
 * NeverHodl™ NHCI — Quick Start (JavaScript / Node.js)
 * No dependencies needed. Works in browser and Node.js 18+.
 */

const BASE = 'https://www.neverhodl.com';

// 1. Get live NHCI score
async function getScore() {
  const res = await fetch(`${BASE}/api/public/nhci`);
  const { btc, crypto, market } = await res.json();

  console.log(`BTC NHCI:   ${btc.score}/100 — ${btc.phase}`);
  console.log(`Signal:     ${btc.signal}`);
  console.log(`BTC Price:  $${market.btc_price_usd.toLocaleString()}`);
  console.log(`Fear/Greed: ${market.fear_greed.value} (${market.fear_greed.classification})`);
  console.log(`Crypto NHCI: ${crypto.score}/100`);

  if (btc.context.descent_guard) console.log(`⚠ DescentGuard: ${btc.context.descent_guard}`);
  if (btc.context.top_risk) console.log(`⚠ TopRisk: ${btc.context.top_risk}`);
}

// 2. Get plain text (for chatbots / AI agents)
async function getScoreText() {
  const res = await fetch(`${BASE}/api/public/nhci/llm`);
  const text = await res.text();
  console.log(text);
}

// 3. Get 30-day history
async function getHistory() {
  const res = await fetch(`${BASE}/api/public/nhci/history?days=30`);
  const { data } = await res.json();

  console.log('Date         Score  Phase');
  console.log('─'.repeat(40));
  for (const d of data.slice(-7)) {
    console.log(`${d.date}   ${d.score.toFixed(1).padStart(5)}  ${d.phase}`);
  }
}

// Run
console.log('=== NeverHodl NHCI — Quick Start ===\n');
await getScore();
console.log('\n--- Plain text (LLM) ---\n');
await getScoreText();
console.log('\n--- Last 7 days ---\n');
await getHistory();
