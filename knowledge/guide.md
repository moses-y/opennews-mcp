# OpenNews MCP Server — Usage Guide

## Overview

This MCP server provides real-time access to a **massive, multi-source crypto & financial news aggregation platform** powered by 6551.io. It aggregates **220+ data sources** across 4 engine categories, covering everything from Bloomberg and Reuters breaking news to exchange listings, meme coin signals, and market anomaly and options flow alerts — all with AI-powered ratings and trading signal analysis.

## Data Source Coverage (4 Categories, 220+ Sources)

### 1. News — 208 sources (engineType: "news")
Premium financial & crypto media, government agencies, social platforms:

| Source Code | Description |
|-------------|-------------|
| 6551News | 6551 platform original analysis |
| 6551Tradfi | 6551 traditional finance news |
| GlobeNewswire | GlobeNewswire — press releases |
| 6551OnChain | Institutional activity |
| tradfinews | tradfinews |
| apewirenews | apewirenews |
| GitHub | GitHub repository activity |
| BWEnews | BWE news wire |
| Bloomberg | Bloomberg — top-tier financial news |
| Reuters | Reuters — global wire service |
| jin10 | 金十数据快讯 |
| A16Z | a16z (Andreessen Horowitz) — leading crypto VC |
| AGGRNEWS | Aggregated news feed |
| Velo | Velo data intelligence |
| BBC | BBC — British Broadcasting Corporation |
| Binance | Binance announcements & blog |
| Blockworks | Blockworks — crypto-native media |
| Business Insider | Business Insider |
| Chainwire | Chainwire — crypto press releases |
| CNBC | CNBC — financial television |
| CNN | CNN — US news network |
| Coindesk | CoinDesk — leading crypto media |
| Cointelegraph | Cointelegraph — crypto media |
| Crypto Narratives | Crypto narrative tracking |
| Decrypt | Decrypt — crypto & web3 media |
| DJ | Dow Jones / The Wall Street Journal |
| DlNews | DL News — crypto investigative journalism |
| FT | Financial Times — premium business news |
| Interfax | Interfax — Russian news agency |
| Medium | Medium blog posts |
| Miami Herald | Miami Herald |
| MS NOW | MS NOW (formerly MSNBC) — US cable news |
| Politico | Politico — US & EU political news |
| PRNewswire | PR Newswire — press releases |
| Techcrunch | TechCrunch — tech & startup news |
| Techinasia | Tech in Asia — Asian tech news |
| Telegram | Telegram channels |
| Telegraph | The Telegraph — UK news |
| The Big Whale | The Big Whale — European crypto media |
| The Block | The Block — crypto data & journalism |
| The Verge | The Verge — tech media |
| Token Relations | Token relations & partnerships |
| Treasury | U.S. Treasury Department — official statements |
| Truth Social | Truth Social — Trump's social platform |
| Twitter | Twitter/X posts from crypto influencers |
| Twitter Profile | Twitter/X profile changes (name, bio updates) |
| USTR | USTR — trade policy announcements |
| Weibo | Weibo (微博) — Chinese social media |
| Wired | Wired magazine — tech journalism |
| Coinbase | Coinbase announcements & blog |
| NATO | NATO |
| Xinhua | Xinhua News Agency |
| WaPo | The Washington Post |
| UK Government | UK Government |
| Translation | Translation Source |
| The White House | The White House |
| The Times | The Times |
| The Information | The Information |
| The Guardian | The Guardian |
| Sky News | Sky News |
| SEC Website | SEC (U.S. Securities and Exchange Commission) |
| SEC Filing | SEC Filing |
| Semafor | Semafor |
| SCMP | South China Morning Post |
| PBoC | People's Bank of China |
| Patent Scope | Patent Scope |
| NYP | New York Post |
| NYT | The New York Times |
| FOX | Fox News |
| Canada Newswire | Canada Newswire |
| Canada Government | Canada Government |
| Business Wire | Business Wire — press releases |
| BILD | BILD |
| Barrons | Barrons |
| Axios | Axios |
| AFP | Agence France-Presse |
| ABC | ABC |
| APNewsAlert | AP News Alert |
| AP | Associated Press |
| CBS | CBS News |
| CBOE Website | CBOE |
| Fortune | Fortune |
| Forbes | Forbes |
| Federal Register | Federal Register |
| EU Commission | EU Commission |
| DOJ Website | U.S. Department of Justice |
| NBC | NBC News |
| Global Times | Global Times |
| Nikkei | Nikkei |
| CCTV | CCTV News |
| CFTC Website | CFTC (Commodity Futures Trading Commission) |
| MSCI | MSCI |
| Federal Reserve | Federal Reserve |
| World Trade Organization | World Trade Organization |
| Yicai | Yicai |
| PayPal | PayPal |
| Crypto in America | Crypto in America coverage |
| SEC HongKong | Hong Kong Securities and Futures Commission |
| ENS | ENS |
| UK SFO | UK Serious Fraud Office |
| Fox Business | Fox Business — US financial news |
| TASS | TASS — Russian state news agency |
| Hadelsblatt | Hadelsblatt — German business |
| Welt | Welt — German newspaper |
| Handelsblatt | Handelsblatt — German business newspaper |
| Ambrey | Ambrey — maritime & geopolitical intelligence |
| ECB | European Central Bank — official communications |
| Adweek | Adweek |
| Puck | Puck |
| Washington Examiner | Washington Examiner |
| The Sun | The Sun |
| Dailywire | Dailywire |
| Breitbart | Breitbart |
| LBC | LBC |
| Google | Google |
| TIME | TIME magazine |
| CNBC TV | CNBC TV |
| N12 TV | N12 — Israeli TV |
| Israel Government | Israeli government |
| The i Paper | The i Paper |
| TMZ | TMZ |
| RIA | RIA Novosti — Russian news agency |
| The Mirror | The Mirror |
| Middle East Eye | Middle East Eye |
| The Spectator | The Spectator |
| BOE | Bank of England |
| OpenAI | OpenAI |
| Substack | Substack |
| MMSnews | MMSnews |
| mlmonchain | mlmonchain |
| farsna | Fars News Agency — Iran |
| OFAC | OFAC |
| WSJ | WSJ |
| Ynet | Ynet |
| Der Spiegel | Der Spiegel |
| Anthropic | Anthropic |
| FNN | FNN |
| IFR | International Financing Review |
| PBS | PBS |
| Nasdaq | Nasdaq |
| Robinhood | Robinhood |
| BFM | BFM |
| NOTUS | NOTUS |
| Kyodo | Kyodo |
| Fitch Ratings | Fitch Ratings |
| Moody's Ratings | Moody's Ratings |
| TV Asahi | TV Asahi |
| TBS | TBS |
| Jiemian | Jiemian |
| FOX TV | FOX TV |
| Iran TV | Iran TV |
| DPA | dpa — German news agency |
| Globe and Mail | Globe and Mail |
| Microsoft | Microsoft |
| UDN | United Daily News — Taiwan |
| Hunterbrook | Hunterbrook |
| CBC | CBC |
| CTV | CTV |
| Kommersant | Kommersant |
| Vedomosti | Vedomosti |
| FBI | FBI |
| Consensys | Consensys |
| FromIran | FromIran |
| YNA | Yonhap — Korean news agency |
| Vesti | Vesti |
| Washington Sun | Washington Sun |
| USA Today | USA Today |
| NPR | NPR |
| Punchbowl | Punchbowl |
| WiWo | WirtschaftsWoche — Germany |
| DB News | DB News |
| Coin Blogs | Coin Blogs |
| Haaretz | Haaretz |
| Japan Government | Japan Government |
| DOD | U.S. Department of Defense |
| Nvidia | NVIDIA newsroom and developer blog |
| CLS | CLS (Cailian Press) |
| MKTNews | MKTNews |
| X-Watch | Selected X accounts: wire services, officials, tech and AI companies |
| MOFCOM | China Ministry of Commerce |
| CTEE | Commercial Times — Taiwan |
| Jiji | Jiji Press |
| TheElec | TheElec |
| AccessNewswire | ACCESS Newswire |
| AlJazeera | Al Jazeera |
| DigiTimes | DigiTimes |
| Chosun | Chosun Ilbo |
| IRNA | IRNA |
| Ukrinform | Ukrinform |
| ETNews | ETNews |
| TrendForce | TrendForce |
| StatusPage | Service status pages |
| BOC | BOC |
| Amazon | Amazon |
| Maeil Business | Maeil Business |
| Apple | Apple |
| JD | JD.com |
| TSMC | TSMC |
| SK hynix | SK hynix |
| NetEase | NetEase |
| Houthi Military | Houthi Military Spokesman |
| Baidu | Baidu |
| Meta | Meta |
| NYAG | New York Attorney General |
| investingLive | investingLive |
| FinancialJuice | FinancialJuice |
| Discord | Discord |
| Daily Signal | Daily Signal |

### 2. Listing — 9 sources (engineType: "listing")
Token listing announcements from major exchanges:

| Source Code | Description |
|-------------|-------------|
| binance | Binance new token listings |
| aster | Aster exchange listings |
| hyperliquid | Hyperliquid perp listings |
| bithumb | Bithumb (Korean exchange) listings |
| upbit | Upbit (Korean exchange) listings |
| robinhood | Robinhood crypto listings |
| bybit | Bybit new token listings |
| okx | OKX new token listings |
| coinbase | Coinbase new token listings |

### 3. Meme — 1 source (engineType: "meme")
Meme coin social sentiment tracking:

| Source Code | Description |
|-------------|-------------|
| twitter | Twitter/X meme coin discussions & viral posts |

### 4. Market — 8 sources (engineType: "market")
Market anomaly detection and quantitative signals:

| Source Code | Description |
|-------------|-------------|
| price_change | Significant price movements (pumps/dumps) |
| funding_rate | Funding rate anomalies (perp futures) |
| funding_diff | Cross-exchange funding rate divergences |
| liquidation | Large liquidation events |
| oi_change | Open interest significant changes |
| smart_money | Smart money position changes |
| stock_deviation | Stock price deviation |
| option_flow | US options volume surges |

Source codes are case-sensitive and matched exactly. `get_news_sources` always returns the current list.

## Available Tools

### Discovery
- **get_news_sources**: Get the full engine tree with all 4 categories and 220+ sources, including metadata (names, icons, AI-enabled status)
- **list_news_types**: Flat list of all source codes for use in filters

### News Search
- **get_latest_news**: Most recent articles across all sources
- **search_news**: Full-text keyword search across all sources
- **search_news_by_coin**: Filter by coin symbol (BTC, ETH, SOL, etc.)
- **get_news_by_source**: Filter by specific source within a category (e.g. engine_type="news", news_type="Bloomberg")
- **get_news_by_engine**: Filter by entire engine category (e.g. "listing" for all exchange listing alerts, "market" for price, funding, liquidation, and options signals)
- **search_news_advanced**: Combined multi-filter search (coins + keywords + engine types + has_coin)

### AI Ratings & Signals
- **get_high_score_news**: Articles with high AI impact scores (0-100 scale)
- **get_news_by_signal**: Filter by AI trading signal — "long" (bullish), "short" (bearish), or "neutral"

### Strategy History
- **get_strategy_list**: List the authenticated user's strategies; each item includes only `id`, `name`, `description`, `enabled`, and `createdAt`
- **get_strategy_hits**: Query triggered event history for one `strategy_id`; returned items match the `strategy.triggered` payload shape

Use `get_strategy_list` first, then pass the returned `id` to `get_strategy_hits`.

### Finance Enhancement
- **search_companies**: Discover company candidates or resolve one exact ticker, CIK, KRX code, DART code, generic typed identifier, or canonical issuer ID
- **get_company_info**: Resolve exactly one issuer and list its SEC/DART filings, research reports, earnings-call transcripts, report forms, and financial item names
- **get_company_report_text**: Fetch one issuer-bound SEC, DART, research, or transcript report by stable `report_id` and `report_type`
- **get_key_market_events**: Query important macro events and configured focus-company earnings dates; estimated schedule rows should be confirmed before alerting or trading
- **get_politician_stock_activity**: Query official U.S. House PTR stock transaction disclosures by ticker, filer, district, date, transaction code, owner code, or disclosed amount bucket; these are disclosure rows, not current holdings
- **list_institution_managers**: List staged SEC Form 13F manager identities and filing coverage metadata without position details; use this before 13F holdings when the manager CIK or exact staged name is unknown
- **get_institution_stock_holdings**: Query one manager's latest SEC Form 13F stock holdings by manager name or manager CIK; these are delayed quarter-end filings from the staged manager universe
- **get_crypto_holdings**: Query wallet-visible on-chain holdings evidence for an institution or address; results are Blockscout address-balance evidence, not proof of beneficial ownership or a trading signal
- **get_crypto_holding_changes**: Query on-chain holdings changes between adjacent snapshots, with optional token, date, and change-type filters

For multi-market issuers, first inspect `ambiguity_candidates[]`, then retry with exactly one exact selector. The MCP tools accept `canonical_issuer_id`, `ticker`, `cik`, `krx_stock_code`, `dart_corp_code`, or `identifier` plus `identifier_type` and `market`. Raw HTTP callers must use the generic `identifier` form. For example, `SEC:0002120882` maps to `identifier=0002120882, identifier_type=cik, market=US`, while `DART:00164779` maps to `identifier=00164779, identifier_type=dart_corp_code, market=KR`.

For stock-disclosure tools, preserve evidence boundaries in answers. House PTR amounts are disclosure buckets and Senate is not supported. Form 13F manager directory results contain identity and filing coverage only; Form 13F holdings are delayed reporting-period evidence and only cover managers staged in Finance Enhance.

For the MCP tool, pass `change_types` as a comma-separated string such as `"increase,decrease"`. `get_crypto_holding_changes` defaults `auto_collect` to false; call `get_crypto_holdings` first with `auto_collect=true` or `force_collect=true` when you need to populate a fresh wallet snapshot.

### US Equity Options (Max plan)
- **get_unusual_option_contracts**: US options unusual activity: high volume vs. open interest, premium, IV change
- **get_option_flow_alerts**: Large-premium option trades and sweeps, by ticker or market-wide
- **get_option_volatility**: Implied volatility: current level, IV rank, term structure, history
- **get_option_skew**: Risk-reversal skew history for one expiry (10 or 25 delta)
- **get_option_summary**: Daily call/put volume, open interest, premium, volume vs. 30-day average
- **get_option_oi_change**: Contracts with the largest open interest increase or decrease

IV values are decimals (0.83 means 83%). Ask-side or bid-side premium shows which side was more aggressive, not a bullish or bearish view. Volume above open interest does not prove new positions; check `get_option_oi_change` on the next trading day.

### Real-time
- **subscribe_latest_news**: WebSocket live feed with optional filters by coins, engine types

Raw `news_wss` protocol summary:
- Connect to `wss://ai.6551.io/open/news_wss?token=YOUR_TOKEN`.
- Client may send text frame `ping`; server returns text frame `pong`.
- Client may send JSON-RPC `news.subscribe` with optional `engineTypes`, `coins`, and `hasCoin`; server confirms with the same request `id`.
- Client may send JSON-RPC `news.unsubscribe`; server confirms success for that request `id`.
- Server pushes `news.update` for matched news, `news.ai_update` for matched news with AI rating fields, and `strategy.triggered` for strategy hits owned by the authenticated user. `strategy.triggered` does not require a separate subscribe method.

## Workflow Examples

1. **Breaking news scan**: `get_latest_news(limit=20)` — see what's happening right now across all 220+ sources
2. **Institutional media only**: `get_news_by_source(engine_type="news", news_type="Bloomberg")` — Bloomberg-only feed
3. **Exchange listing alpha**: `get_news_by_engine(engine_type="listing")` — catch new token listings on Binance, Coinbase, Upbit, etc.
4. **Smart money moves**: `get_news_by_source(engine_type="market", news_type="smart_money")` — smart money position changes
5. **Market anomalies**: `get_news_by_engine(engine_type="market")` — price spikes, liquidations, OI changes, funding rate divergences
6. **Options volume surges**: `get_news_by_source(engine_type="market", news_type="option_flow")` — US options volume alerts
7. **Coin deep-dive**: `search_news_by_coin(coin="ETH", limit=30)` — all ETH-related news across every source
8. **Bullish signals**: `get_news_by_signal(signal="long")` — AI-detected bullish catalysts
9. **Multi-filter power search**: `search_news_advanced(coins="BTC,ETH", engine_types="news:Bloomberg,Reuters;market:", keyword="ETF")` — Bloomberg & Reuters ETF news for BTC/ETH plus all market signals
10. **Live monitoring**: `subscribe_latest_news(wait_seconds=15, coins="BTC", engine_types="news:;market:")` — real-time BTC news + market anomalies
11. **Strategy hit review**: `get_strategy_list(limit=20)`, then `get_strategy_hits(strategy_id=42, limit=20)` — inspect historical events that matched a user strategy
12. **Company filings workflow**: `search_companies(keyword="Hynix")`, choose one candidate, call `get_company_info(canonical_issuer_id="SEC:0002120882")`, then call `get_company_report_text(canonical_issuer_id="SEC:0002120882", report_id="<catalog id>", report_type="SEC")`
13. **Market event calendar**: `get_key_market_events(start_date="2026-07-21", end_date="2026-08-31", importance="high", limit=10)` — inspect macro and focus-company earnings dates
14. **House PTR activity**: `get_politician_stock_activity(source_year=2026, ticker="AAPL", transaction_codes="P,S", limit=25)` — inspect official House transaction disclosures
15. **13F manager directory**: `list_institution_managers(search="Berkshire", limit=5)` — find staged manager CIKs and filing coverage
16. **13F holdings evidence**: `get_institution_stock_holdings(institution="0001067983", limit=25)` — inspect delayed SEC manager filing evidence
17. **On-chain holdings evidence**: `get_crypto_holdings(address="0x...", chain="ethereum", token_symbol="ETH")` — inspect visible wallet-balance evidence
18. **Options activity check**: `get_option_summary(ticker="NVDA")`, then `get_unusual_option_contracts(ticker="NVDA")` and `get_option_flow_alerts(ticker="NVDA", sweep_only=true)`; next trading day, `get_option_oi_change(ticker="NVDA")`

## Data Structure

Each news article contains:
- `id`: Unique article ID
- `text`: Article headline/content
- `newsType`: Source code (e.g. "Bloomberg", "binance", "price_change")
- `engineType`: Engine category ("news", "listing", "meme", "market")
- `link`: URL to original article
- `coins`: Array of related coins `[{symbol, market_type, match}]`
- `aiRating`: AI analysis object:
  - `score`: Impact score 0-100
  - `grade`: Letter grade (A/B/C/D)
  - `signal`: Trading signal ("long" / "short" / "neutral")
  - `status`: Analysis status ("done" = completed)
  - `summary`: Chinese summary
  - `enSummary`: English summary
- `ts`: ISO timestamp
