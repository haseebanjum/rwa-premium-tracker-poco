# RWA Premium Tracker

**Build with CMC: API Hackathon, Round 2 — Real World Assets track**

Are you overpaying for a tokenised stock or gold? This dashboard compares the
tokenised price of real-world assets against their underlying TradFi price,
so you can see the premium or discount at a glance, issuer by issuer.

## What it does

- Compare tokenised NVDA, AAPL, TSLA, MSFT, AMZN, META, GOOGL, AMD, NFLX,
  GOLD, silver (XAG), SPY and a US Treasury token (OUSG) against the
  underlying price
- Premium / discount badges and bars, 24h volume, and a volume-weighted
  issuer breakdown (Backed, bStocks, Paxos, Ondo, Swarm, Tether Gold…)
- **Customisable:** search and add your own assets, remove and reorder
  cards, and enter your own quantity and buy price per asset — the portfolio
  section updates live with value, cost and P&L vs cost and vs underlying
- **History:** 7-day and 30-day premium and price history per asset, so you
  can tell whether today's premium is normal or a spike
- Works on a phone, with large tap targets

## Demo vs live data

`index.html` is a self-contained demo. Its prices are clearly labelled
sample data, so the layout and customisation can be judged without an API key.

Live data comes from the CoinMarketCap Pro API, via the tiny proxy in
`server.py` — your API key never goes in the repo or in the browser.

## CoinMarketCap API endpoints used

- `GET /v5/real-world-assets/assets/list` — tokenised quotes (average
  tokenised price, tokenised market cap, 24h volume)
- `GET /v5/real-world-assets/quotes/latest` — latest tokenised price,
  underlying tokens and TradFi markets for chosen assets
- `GET /v5/real-world-assets/info` — static metadata (name, description,
  logo, website)
- `GET /v5/real-world-assets/map` — resolve symbols to stable `rwa_id`s
- `GET /v2/cryptocurrency/quotes/latest` — crypto quotes for comparison
  (e.g. BTC)

Note: `/v5/real-world-assets/market-pairs/list` needs a Growth plan or
higher, so it is deliberately **not** used — the tracker works on the free
Startup tier given to hackathon participants.

## Run the demo

Open `index.html` in a browser. No build step, no install.

## Run with live CMC data

```bash
export CMC_API_KEY="your-key-here"
python3 server.py
# open http://localhost:8000
```

`server.py` serves `index.html` and proxies:

- `GET /api/rwa/quotes?symbol=NVDA,GOLD` → CMC
  `/v5/real-world-assets/quotes/latest`
- `GET /api/rwa/list?asset_type=stock` → CMC
  `/v5/real-world-assets/assets/list`

The key is read from the environment only. Never commit it — see
`.gitignore`.

## What the API made possible / got in the way

- Made possible: one API gives both the tokenised price and the underlying
  TradFi markets for the same asset, which is exactly the comparison this
  tool needs; the RWA list endpoint is cheap in credits (1 per 250 assets).
- Got in the way: market-pairs need Growth+, so issuer-level price
  comparison has to come from the aggregate quotes instead; historical
  RWA data is limited, so the 7/30-day history in the demo is sample data
  until a history endpoint is available.

## Submission

- Track: Real World Assets
- Hackathon: Build with CMC, Round 2 (18 Nov – 9 Dec 2026)
- Demo: open `index.html`
- Live: run `server.py` with `CMC_API_KEY` set
