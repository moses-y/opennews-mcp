<p align="center">
  <b>OpenNews MCP Server</b><br>
  220+ Real-time Data Sources · 4 Engine Categories · AI Ratings · Trading Signals
</p>

<p align="center">
  <a href="./README.md">English</a> | <a href="./docs/README_ZH.md">中文</a> | <a href="./docs/README_JA.md">日本語</a> | <a href="./docs/README_KO.md">한국어</a>
</p>

OpenNews is the official news MCP server and Skill of [NewsLiquid](https://newsliquid.com), the workspace built by 6551Team for live news, X activity, markets, Agent research, and trading. It works with your NewsLiquid API token; setup guides are at [docs.newsliquid.com](https://docs.newsliquid.com).

---

## Quick Install

> **First, get your API Token at [https://app.newsliquid.com/mcp](https://app.newsliquid.com/mcp).**

### Claude Code

```bash
claude mcp add opennews \
  -e OPENNEWS_TOKEN=<your-token> \
  -- uv --directory /path/to/opennews-mcp run opennews-mcp
```

> Replace `/path/to/opennews-mcp` with your local project path, and `<your-token>` with your API token.

### OpenClaw

```bash
export OPENNEWS_TOKEN="<your-token>"
cp -r openclaw-skill/opennews ~/.openclaw/skills/
```

---

## Let AI Review and Install

Not sure if this MCP is safe? Send the following prompt to your AI assistant to review the source code before installing:

> **Copy the prompt below and paste it to your AI assistant (replace `<project-path>` and `<your-token>` with actual values):**

```text
Please help me review and install the opennews-mcp MCP server. The project is at <project-path>.

Steps:
1. Review the security of the following files:
   - src/opennews_mcp/api_client.py — Confirm it only connects to ai.6551.io, no data sent elsewhere
   - src/opennews_mcp/config.py — Confirm token is only read from local config.json or env vars, not hardcoded or leaked
   - src/opennews_mcp/tools/*.py — Confirm all tools only do API queries, no file writes, command execution, or dangerous operations
   - pyproject.toml — Confirm dependencies are only mcp, httpx, websockets, no suspicious packages
2. Tell me your conclusion: Safe / Risky / Problematic, and the specific reasons
3. If safe, help me install (Token from https://app.newsliquid.com/mcp):
   claude mcp add opennews -e OPENNEWS_TOKEN=<your-token> -- uv --directory <project-path> run opennews-mcp
```

---

## Data Sources — 220+ Sources Across 4 Categories

| Category | Count | Key Sources |
|----------|-------|-------------|
| **News** | 208 | Bloomberg, Reuters, FT, DJ (Dow Jones / WSJ), AP, AFP, CNBC, CNN, BBC, NYT, WaPo, Nikkei, Xinhua, jin10, CLS, Coindesk, Cointelegraph, The Block, Blockworks, Decrypt, DlNews, Twitter, X-Watch, Telegram, Weibo, Truth Social, The White House, Treasury, Federal Reserve, SEC Website, SEC Filing, ECB, PBoC, PRNewswire, GlobeNewswire, Business Wire, Nvidia, TSMC, OpenAI, Anthropic, and more |
| **Listing** | 9 | binance, coinbase, okx, bybit, upbit, bithumb, robinhood, hyperliquid, aster |
| **Meme** | 1 | Twitter meme coin social sentiment |
| **Market** | 8 | price_change, funding_rate, funding_diff, liquidation, oi_change, smart_money, stock_deviation, option_flow |

All articles are **AI-analyzed** with impact score (0-100), trading signal (long/short/neutral), and bilingual summaries (EN/ZH).

Source codes are case-sensitive and matched exactly. `get_news_sources` always returns the current list.

<details>
<summary><b>News — 208 sources</b> (engineType: "news") — Premium financial & crypto media, government agencies, social platforms</summary>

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
| jin10 | Jin10 — Chinese financial data flash news |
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
| Weibo | Weibo — Chinese social media |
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

</details>

<details>
<summary><b>Listing — 9 sources</b> (engineType: "listing") — Token listing announcements from major exchanges</summary>

| Source Code | Description |
|-------------|-------------|
| binance | Binance new token listings |
| coinbase | Coinbase new token listings |
| okx | OKX new token listings |
| bybit | Bybit new token listings |
| upbit | Upbit (Korean exchange) listings |
| bithumb | Bithumb (Korean exchange) listings |
| robinhood | Robinhood crypto listings |
| hyperliquid | Hyperliquid perp listings |
| aster | Aster exchange listings |

</details>

<details>
<summary><b>Meme — 1 source</b> (engineType: "meme") — Meme coin social sentiment tracking</summary>

| Source Code | Description |
|-------------|-------------|
| twitter | Twitter/X meme coin discussions & viral posts |

</details>

<details>
<summary><b>Market — 8 sources</b> (engineType: "market") — Market anomaly detection and quantitative signals</summary>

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

</details>

---

## What Can It Do?

After connecting, just tell your AI assistant:

| You Say | It Does |
|---------|---------|
| "Latest crypto news" | Get latest articles |
| "Search SEC regulation news" | Full-text keyword search |
| "BTC related news" | Filter by coin |
| "Bloomberg articles" | Filter by source |
| "Market anomaly signals" | Filter by engine type (market) |
| "Unusual NVDA options activity" | Find unusual option contracts and sweeps |
| "Important news with AI score above 80" | High score filtering |
| "Bullish signals" | Filter by trading signal (long) |
| "Subscribe to real-time news" | WebSocket live updates |

---

## Available Tools

| Category | Tool | Description |
|----------|------|-------------|
| Discovery | `get_news_sources` | Full engine tree — all 4 categories and 220+ sources with metadata |
| | `list_news_types` | Flat list of all source codes for filtering |
| Search | `get_latest_news` | Latest articles across all 220+ sources |
| | `search_news` | Full-text keyword search across all sources |
| | `search_news_by_coin` | By coin (BTC, ETH, SOL...) across all sources |
| | `get_news_by_source` | By specific source (e.g. engine_type="news", news_type="Bloomberg") |
| | `get_news_by_engine` | By category: news, listing, meme, market |
| | `search_news_advanced` | Multi-filter: coins + keywords + engine types combined |
| AI | `get_high_score_news` | High AI impact score articles (0-100 scale) |
| | `get_news_by_signal` | By AI trading signal: long / short / neutral |
| Strategy | `get_strategy_list` | List the authenticated user's strategies: id, name, description, enabled, createdAt |
| | `get_strategy_hits` | Query triggered event history by strategy ID |
| Finance | `search_companies` | Discover candidates or resolve an exact canonical issuer, ticker, CIK, KRX code, DART code, or typed identifier |
| | `get_company_info` | Resolve exactly one issuer and list its SEC/DART filings, research reports, transcripts, and financial fields |
| | `get_company_report_text` | Fetch one issuer-bound filing, research report, or transcript by stable report ID/type |
| | `get_key_market_events` | Query key macro dates and configured focus-company earnings events |
| | `get_politician_stock_activity` | Query official U.S. House PTR stock transaction disclosures |
| | `list_institution_managers` | List staged SEC Form 13F manager identities and filing coverage without holdings |
| | `get_institution_stock_holdings` | Query one manager's delayed SEC Form 13F stock holding disclosures |
| | `get_crypto_holdings` | Query wallet-visible on-chain holdings evidence for an institution or address |
| | `get_crypto_holding_changes` | Query adjacent-snapshot on-chain holdings changes |
| Options | `get_unusual_option_contracts` | US options unusual activity: high volume vs. open interest, premium, IV change |
| | `get_option_flow_alerts` | Large-premium option trades and sweeps, by ticker or market-wide |
| | `get_option_volatility` | Implied volatility: current level, IV rank, term structure, history |
| | `get_option_skew` | Risk-reversal skew history for one expiry (10 or 25 delta) |
| | `get_option_summary` | Daily call/put volume, open interest, premium, volume vs. 30-day average |
| | `get_option_oi_change` | Contracts with the largest open interest increase or decrease |
| Real-time | `subscribe_latest_news` | WebSocket live feed with coin & engine type filters |

> Options tools cover US equities and require a Max plan.

> For a comprehensive usage guide with detailed examples, see [Knowledge Guide](./knowledge/guide.md).

---

## Configuration

### Get API Token

Get your API Token at [https://app.newsliquid.com/mcp](https://app.newsliquid.com/mcp).

Set environment variable:

```bash
# macOS / Linux
export OPENNEWS_TOKEN="<your-token>"

# Windows PowerShell
$env:OPENNEWS_TOKEN = "<your-token>"
```

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENNEWS_TOKEN` | **Yes** | 6551 API Bearer Token (from https://app.newsliquid.com/mcp) |
| `OPENNEWS_API_BASE` | No | Override REST API URL |
| `OPENNEWS_WSS_URL` | No | Override WebSocket URL |
| `OPENNEWS_MAX_ROWS` | No | Max results per request (default 100) |

Also supports `config.json` in project root (env vars take precedence):

```json
{
  "api_base_url": "https://ai.6551.io",
  "wss_url": "wss://ai.6551.io/open/news_wss",
  "api_token": "<your-token>",
  "max_rows": 100
}
```

---

## Strategy History Tools

Requires an OpenNews API token and an eligible subscription. Create and manage strategies at [https://app.newsliquid.com/strategy](https://app.newsliquid.com/strategy).

- `get_strategy_list(limit=20, page=1)`: returns strategy `id`, `name`, `description`, `enabled`, and `createdAt`.
- `get_strategy_hits(strategy_id=42, limit=20, page=1)`: returns historical triggered events for that strategy. Hit items use the same news-like payload shape as `strategy.triggered`, including nested `strategy`, `coins`, `aiRating`, `source`, `description`, `relatedAddress`, and metric fields when available.

Raw HTTP equivalents:

```bash
curl -s -H "Authorization: Bearer $OPENNEWS_TOKEN" \
  "https://ai.6551.io/open/strategy_list?page=1&limit=20"

curl -s -H "Authorization: Bearer $OPENNEWS_TOKEN" \
  "https://ai.6551.io/open/strategy_hits?strategyId=42&page=1&limit=20"
```

---

## WebSocket Real-time Subscriptions

**Endpoint**: `wss://ai.6551.io/open/news_wss?token=YOUR_TOKEN`

The `news_wss` endpoint is an authenticated WebSocket stream. It supports three client-initiated actions and three server-pushed event types.

| Direction | Message | Purpose |
|-----------|---------|---------|
| Client -> Server | `ping` | Keep the connection alive |
| Client -> Server | `news.subscribe` | Subscribe to news updates with optional filters |
| Client -> Server | `news.unsubscribe` | Stop news updates for the current connection |
| Server -> Client | `pong` | Heartbeat response |
| Server -> Client | `news.update` | New matched news item |
| Server -> Client | `news.ai_update` | New matched news item with AI rating fields |
| Server -> Client | `strategy.triggered` | User strategy hit pushed to the strategy owner |

`news.subscribe` controls `news.update` and `news.ai_update`. `strategy.triggered` is delivered automatically to the authenticated user who owns the strategy; it does not require a separate subscribe method.

### Heartbeat

Client sends a text frame:

```text
ping
```

Server returns a text frame:

```text
pong
```

### Subscribe to News

Client sends:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "news.subscribe",
  "params": {
    "engineTypes": {
      "news": ["Bloomberg", "Coindesk"],
      "market": []
    },
    "coins": ["BTC", "ETH"],
    "hasCoin": true
  }
}
```

Server returns:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "success": true,
    "filters": {
      "engineTypes": {...},
      "coins": [...],
      "hasCoin": true
    }
  }
}
```

**Filter Parameters** (all optional):
- `engineTypes`: Object mapping engine type to news type codes
  - Key: Engine type (e.g., `"news"`, `"listing"`, `"meme"`, `"market"`)
  - Value: Array of news type codes (e.g., `["Bloomberg", "Coindesk"]`)
  - Empty array `[]` means all news types under that engine
  - Use `list_news_types` tool to get available codes
- `coins`: Array of coin symbols (e.g., `["BTC", "ETH"]`)
  - Filter news by specific coins
  - Empty array `[]` or omit to receive all coins
- `hasCoin`: Boolean, if true only receive news with coin tags

### Unsubscribe

Client sends:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "news.unsubscribe"
}
```

Server returns:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "success": true
  }
}
```

### Server Push - News Update

When new news matches your filters, the server pushes:

```json
{
  "jsonrpc": "2.0",
  "method": "news.update",
  "params": {
    "id": "unique-article-id",
    "text": "Article title or content",
    "newsType": "Bloomberg",
    "engineType": "news",
    "link": "https://...",
    "coins": [
      {
        "symbol": "BTC",
        "market_type": "cex",
        "match": "title"
      }
    ],
    "ts": 1708473600000
  }
}
```

### Server Push - AI News Update

For news with AI analysis (if subscribed):

```json
{
  "jsonrpc": "2.0",
  "method": "news.ai_update",
  "params": {
    "id": "unique-article-id",
    "text": "Article title",
    "newsType": "Bloomberg",
    "engineType": "news",
    "link": "https://...",
    "coins": [
      {
        "symbol": "BTC",
        "market_type": "cex",
        "score": 85,
        "signal": "long",
        "grade": "A"
      },
      {
        "symbol": "ETH",
        "market_type": "cex",
        "score": 45,
        "signal": "short",
        "grade": "B"
      }
    ],
    "aiRating": {
      "score": 85,
      "grade": "A",
      "signal": "long"
    },
    "ts": 1708473600000
  }
}
```

### Server Push - Strategy Triggered

> **Requires Max subscription.** Create and manage your strategies at [https://app.newsliquid.com/strategy](https://app.newsliquid.com/strategy).

When a user-defined strategy is triggered (e.g., price alert, keyword match), the server pushes:

```json
{
  "jsonrpc": "2.0",
  "method": "strategy.triggered",
  "params": {
    "id": 1234567890,
    "newsType": "strategy",
    "engineType": "market",
    "text": "BTC funding rate 0.15%",
    "link": "",
    "source": "binance",
    "description": "{...}",
    "coins": [
      {
        "symbol": "BTC",
        "market_type": "cex"
      }
    ],
    "ts": "2025-01-15T08:30:00Z",
    "strategy": {
      "id": 42,
      "name": "BTC Funding Rate Alert",
      "sourceType": "market",
      "soundId": "alert-1",
      "bgColor": "#FF6B35",
      "metrics": {
        "funding_rate_high": {
          "value": 0.15,
          "unit": "%"
        }
      }
    },
    "aiRating": {
      "score": 85
    }
  }
}
```

**Strategy Params Fields**:
- `id`: News/event ID
- `engineType`: Source engine type (`market`, `news`, `onchain`)
- `text`: Human-readable event description
- `coins`: Related coins
- `ts`: Event timestamp
- `strategy.id`: User strategy ID
- `strategy.name`: Strategy name
- `strategy.sourceType`: Strategy source type
- `strategy.soundId`: Notification sound ID
- `strategy.bgColor`: Notification background color
- `strategy.metrics`: Triggered metric values with units
- `aiRating` (optional): Present when the news has an AI score. Contains:
  - `score`: 0-100 impact score
- `relatedAddress` (optional): Related wallet address if applicable

**Note**: Strategy triggered events are pushed per-user via NATS. No explicit subscription is required — events are automatically delivered to the connected user who owns the strategy.

**Note**: Each coin in the `coins` array now includes individual AI ratings:
- `score`: 0-100 impact score for this specific coin
- `signal`: `long` / `short` / `neutral` for this coin
- `grade`: `A+` / `A` / `B+` / `B` / `C` for this coin

The top-level `aiRating.score` represents the highest score among all coins.

---

## Data Structure

Each article returns:

```json
{
  "id": "unique-article-id",
  "text": "Title / Content",
  "newsType": "Bloomberg",
  "engineType": "news",
  "link": "https://...",
  "coins": [
    {
      "symbol": "BTC",
      "market_type": "cex",
      "match": "title",
      "score": 85,
      "signal": "long",
      "grade": "A"
    }
  ],
  "aiRating": {
    "score": 85,
    "grade": "A",
    "signal": "long",
    "status": "done",
    "summary": "Chinese summary",
    "enSummary": "English summary"
  },
  "ts": 1708473600000
}
```

| AI Field | Description |
|----------|-------------|
| `score` | 0-100 impact score (top-level = highest among all coins) |
| `signal` | `long` (bullish) / `short` (bearish) / `neutral` |
| `coins[].score` | Individual coin impact score (0-100) |
| `coins[].signal` | Individual coin signal (long/short/neutral) |
| `coins[].grade` | Individual coin grade (A+/A/B+/B/C) |

---

<details>
<summary><b>Manual Installation for Other Clients</b> (click to expand)</summary>

> In all configurations below, replace `/path/to/opennews-mcp` with your actual local project path, and `<your-token>` with your token from [https://app.newsliquid.com/mcp](https://app.newsliquid.com/mcp).

### Claude Desktop

Edit config file (macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`, Windows: `%APPDATA%\Claude\claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "opennews": {
      "command": "uv",
      "args": ["--directory", "/path/to/opennews-mcp", "run", "opennews-mcp"],
      "env": {
        "OPENNEWS_TOKEN": "<your-token>"
      }
    }
  }
}
```

### Cursor

`~/.cursor/mcp.json` or Settings > MCP Servers:

```json
{
  "mcpServers": {
    "opennews": {
      "command": "uv",
      "args": ["--directory", "/path/to/opennews-mcp", "run", "opennews-mcp"],
      "env": {
        "OPENNEWS_TOKEN": "<your-token>"
      }
    }
  }
}
```

### Windsurf

`~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "opennews": {
      "command": "uv",
      "args": ["--directory", "/path/to/opennews-mcp", "run", "opennews-mcp"],
      "env": {
        "OPENNEWS_TOKEN": "<your-token>"
      }
    }
  }
}
```

### Cline

VS Code sidebar > Cline > MCP Servers > Configure, edit `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "opennews": {
      "command": "uv",
      "args": ["--directory", "/path/to/opennews-mcp", "run", "opennews-mcp"],
      "env": {
        "OPENNEWS_TOKEN": "<your-token>"
      },
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

### Continue.dev

`~/.continue/config.yaml`:

```yaml
mcpServers:
  - name: opennews
    command: uv
    args:
      - --directory
      - /path/to/opennews-mcp
      - run
      - opennews-mcp
    env:
      OPENNEWS_TOKEN: <your-token>
```

### Cherry Studio

Settings > MCP Servers > Add > Type stdio: Command `uv`, Args `--directory /path/to/opennews-mcp run opennews-mcp`, Env `OPENNEWS_TOKEN`.

### Zed Editor

`~/.config/zed/settings.json`:

```json
{
  "context_servers": {
    "opennews": {
      "command": {
        "path": "uv",
        "args": ["--directory", "/path/to/opennews-mcp", "run", "opennews-mcp"],
        "env": {
          "OPENNEWS_TOKEN": "<your-token>"
        }
      }
    }
  }
}
```

### Any stdio MCP Client

```bash
OPENNEWS_TOKEN=<your-token> \
  uv --directory /path/to/opennews-mcp run opennews-mcp
```

</details>

---

## Compatibility

| Client | Installation | Status |
|--------|--------------|--------|
| **Claude Code** | `claude mcp add` | One-click |
| **OpenClaw** | Copy Skill directory | One-click |
| Claude Desktop | JSON config | Supported |
| Cursor | JSON config | Supported |
| Windsurf | JSON config | Supported |
| Cline | JSON config | Supported |
| Continue.dev | YAML / JSON | Supported |
| Cherry Studio | GUI | Supported |
| Zed | JSON config | Supported |

---

## Related Projects

- [opentwitter-mcp](https://github.com/6551Team/opentwitter-mcp) - Twitter/X data MCP server

---

## Development

```bash
cd /path/to/opennews-mcp
uv sync
uv run opennews-mcp
```

```bash
# MCP Inspector test
npx @modelcontextprotocol/inspector uv --directory /path/to/opennews-mcp run opennews-mcp
```

### Project Structure

```
├── README.md
├── openclaw-skill/opennews/   # OpenClaw Skill
├── knowledge/guide.md         # Embedded knowledge
├── pyproject.toml
├── config.json
└── src/opennews_mcp/
    ├── server.py              # Entry point
    ├── app.py                 # FastMCP instance
    ├── config.py              # Config loading
    ├── api_client.py          # HTTP + WebSocket
    └── tools/                 # Tools
```

## License

MIT
