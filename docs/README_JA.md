<p align="center">
  <b>OpenNews MCP Server</b><br>
  220+ リアルタイムデータソース · 4 エンジンカテゴリ · AI 評価 · トレーディングシグナル
</p>

<p align="center">
  <a href="../README.md">English</a> | <a href="./README_ZH.md">中文</a> | <a href="./README_JA.md">日本語</a> | <a href="./README_KO.md">한국어</a>
</p>

OpenNews は、6551Team が開発する [NewsLiquid](https://newsliquid.com)（リアルタイムニュース、X の動向、マーケット、Agent リサーチ、取引を 1 つにまとめたワークスペース）の公式ニュース MCP サーバー兼 Skill です。NewsLiquid の API Token で利用でき、導入手順は [docs.newsliquid.com](https://docs.newsliquid.com) にあります。

---

## クイックインストール

> **まず、[https://app.newsliquid.com/mcp](https://app.newsliquid.com/mcp) で API Token を取得してください。**

### Claude Code

```bash
claude mcp add opennews \
  -e OPENNEWS_TOKEN=<your-token> \
  -- uv --directory /path/to/opennews-mcp run opennews-mcp
```

> `/path/to/opennews-mcp` をローカルのプロジェクトパスに、`<your-token>` を API Token に置き換えてください。

### OpenClaw

```bash
export OPENNEWS_TOKEN="<your-token>"
cp -r openclaw-skill/opennews ~/.openclaw/skills/
```

---

## AI にレビュー＆インストールしてもらう

この MCP が安全かどうか不安ですか？以下のプロンプトを AI アシスタントに送信すれば、ソースコードをレビューしてからインストールしてくれます：

> **以下のプロンプトをコピーして AI アシスタントに送信してください（`<project-path>` と `<your-token>` を実際の値に置き換え）：**

```text
opennews-mcp という MCP サーバーをレビューしてインストールしてください。プロジェクトはローカルの <project-path> にあります。

手順：
1. 以下のファイルのセキュリティを確認：
   - src/opennews_mcp/api_client.py — ai.6551.io のみに接続し、他のアドレスにデータを送信していないことを確認
   - src/opennews_mcp/config.py — トークンがローカルの config.json または環境変数からのみ読み取られ、ハードコードや漏洩がないことを確認
   - src/opennews_mcp/tools/*.py — すべてのツールが API クエリのみを実行し、ファイル書き込み、コマンド実行、その他の危険な操作がないことを確認
   - pyproject.toml — 依存関係が mcp、httpx、websockets のみで、不審なパッケージがないことを確認
2. レビュー結論を教えてください：安全 / リスクあり / 問題あり、具体的な理由とともに
3. 安全であれば、インストールを実行（Token は https://app.newsliquid.com/mcp から取得）：
   claude mcp add opennews -e OPENNEWS_TOKEN=<your-token> -- uv --directory <project-path> run opennews-mcp
```

---

## データソース — 4カテゴリ 220+ ソース

| カテゴリ | 数量 | 主なソース |
|---------|------|-----------|
| **News** | 208 | Bloomberg、Reuters、FT、DJ (Dow Jones / WSJ)、AP、AFP、CNBC、CNN、BBC、NYT、WaPo、Nikkei、Xinhua、jin10、CLS、Coindesk、Cointelegraph、The Block、Blockworks、Decrypt、DlNews、Twitter、X-Watch、Telegram、Weibo、Truth Social、The White House、Treasury、Federal Reserve、SEC Website、SEC Filing、ECB、PBoC、PRNewswire、GlobeNewswire、Business Wire、Nvidia、TSMC、OpenAI、Anthropic など |
| **Listing** | 9 | binance、coinbase、okx、bybit、upbit、bithumb、robinhood、hyperliquid、aster |
| **Meme** | 1 | Twitter ミームコインソーシャルセンチメント |
| **Market** | 8 | price_change、funding_rate、funding_diff、liquidation、oi_change、smart_money、stock_deviation、option_flow |

すべての記事は **AI 分析済み** — 影響度スコア（0-100）、トレーディングシグナル（long/short/neutral）、中英バイリンガル要約付き。

ソースコードは大文字・小文字を区別し、完全一致で照合されます。最新の一覧は `get_news_sources` で取得できます。

<details>
<summary><b>News — 208 ソース</b>（engineType: "news"）— プレミアム金融・暗号メディア、政府機関、ソーシャルプラットフォーム</summary>

| ソースコード | 説明 |
|-------------|------|
| 6551News | 6551 プラットフォームオリジナル分析 |
| 6551Tradfi | 6551 traditional finance news |
| GlobeNewswire | GlobeNewswire — プレスリリース |
| 6551OnChain | Institutional activity |
| tradfinews | tradfinews |
| apewirenews | apewirenews |
| GitHub | GitHub repository activity |
| BWEnews | BWE ニュースワイヤー |
| Bloomberg | ブルームバーグ — トップクラスの金融ニュース |
| Reuters | ロイター — グローバル通信社 |
| jin10 | 金十データ — 中国金融速報 |
| A16Z | a16z（Andreessen Horowitz）— 大手暗号VC |
| AGGRNEWS | アグリゲートニュースフィード |
| Velo | Velo データインテリジェンス |
| BBC | BBC — 英国放送協会 |
| Binance | Binance アナウンス＆ブログ |
| Blockworks | Blockworks — 暗号ネイティブメディア |
| Business Insider | Business Insider |
| Chainwire | Chainwire — 暗号プレスリリース |
| CNBC | CNBC — 金融テレビ |
| CNN | CNN — 米国ニュースネットワーク |
| Coindesk | CoinDesk — 大手暗号メディア |
| Cointelegraph | Cointelegraph — 暗号メディア |
| Crypto Narratives | 暗号ナラティブトラッキング |
| Decrypt | Decrypt — 暗号＆Web3メディア |
| DJ | Dow Jones / The Wall Street Journal |
| DlNews | DL News — 暗号調査報道 |
| FT | フィナンシャル・タイムズ — プレミアムビジネスニュース |
| Interfax | Interfax — ロシア通信社 |
| Medium | Medium ブログ |
| Miami Herald | Miami Herald |
| MS NOW | MS NOW（旧 MSNBC）— 米国ケーブルニュース |
| Politico | Politico — 米欧政治ニュース |
| PRNewswire | PR Newswire — プレスリリース |
| Techcrunch | TechCrunch — テック＆スタートアップニュース |
| Techinasia | Tech in Asia — アジアテックニュース |
| Telegram | Telegram チャンネル |
| Telegraph | テレグラフ — 英国ニュース |
| The Big Whale | The Big Whale — 欧州暗号メディア |
| The Block | The Block — 暗号データ＆ジャーナリズム |
| The Verge | The Verge — テックメディア |
| Token Relations | トークン関係＆パートナーシップ |
| Treasury | 米国財務省 — 公式声明 |
| Truth Social | Truth Social — トランプのソーシャルプラットフォーム |
| Twitter | Twitter/X 暗号インフルエンサーの投稿 |
| Twitter Profile | Twitter/X プロフィール変更（名前・自己紹介更新） |
| USTR | USTR — 通商政策発表 |
| Weibo | Weibo（微博）— 中国ソーシャルメディア |
| Wired | Wired — テックジャーナリズム |
| Coinbase | Coinbase アナウンス＆ブログ |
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
| Business Wire | Business Wire — プレスリリース |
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
| Crypto in America | 米国暗号業界カバレッジ |
| SEC HongKong | Hong Kong Securities and Futures Commission |
| ENS | ENS |
| UK SFO | UK Serious Fraud Office |
| Fox Business | Fox Business — 米国金融ニュース |
| TASS | TASS — ロシア国営通信社 |
| Hadelsblatt | Hadelsblatt — ドイツビジネス |
| Welt | Welt — ドイツ新聞 |
| Handelsblatt | Handelsblatt — ドイツビジネス新聞 |
| Ambrey | Ambrey — 海事＆地政学インテリジェンス |
| ECB | 欧州中央銀行 — 公式コミュニケーション |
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
<summary><b>Listing — 9 ソース</b>（engineType: "listing"）— 主要取引所のトークン上場アナウンス</summary>

| ソースコード | 説明 |
|-------------|------|
| binance | Binance 新トークン上場 |
| coinbase | Coinbase 新トークン上場 |
| okx | OKX 新トークン上場 |
| bybit | Bybit 新トークン上場 |
| upbit | Upbit（韓国取引所）上場 |
| bithumb | Bithumb（韓国取引所）上場 |
| robinhood | Robinhood 暗号上場 |
| hyperliquid | Hyperliquid パーペチュアル上場 |
| aster | Aster 取引所上場 |

</details>

<details>
<summary><b>Meme — 1 ソース</b>（engineType: "meme"）— ミームコインソーシャルセンチメントトラッキング</summary>

| ソースコード | 説明 |
|-------------|------|
| twitter | Twitter/X ミームコイン議論＆バイラル投稿 |

</details>

<details>
<summary><b>Market — 8 ソース</b>（engineType: "market"）— マーケット異常検出＆クオンツシグナル</summary>

| ソースコード | 説明 |
|-------------|------|
| price_change | 大幅な価格変動（急騰/急落） |
| funding_rate | ファンディングレート異常（パーペチュアル先物） |
| funding_diff | 取引所間ファンディングレート乖離 |
| liquidation | 大口清算イベント |
| oi_change | 建玉の大幅変動 |
| smart_money | スマートマネーのポジション変動 |
| stock_deviation | 株価の乖離 |
| option_flow | 米国株オプションの出来高急増 |

</details>

---

## 何ができる？

接続後、AI アシスタントに話しかけるだけ：

| あなたが言う | 実行される操作 |
|-------------|---------------|
| 「最新の暗号通貨ニュース」 | 最新記事を取得 |
| 「SEC 規制のニュースを検索」 | 全文キーワード検索 |
| 「BTC 関連ニュース」 | 通貨でフィルタ |
| 「Bloomberg の記事」 | ソースでフィルタ |
| 「マーケット異常シグナル」 | エンジンタイプでフィルタ（market） |
| 「NVDA のオプション異常取引」 | 異常な契約とスイープを検索 |
| 「AI スコア 80 以上の重要ニュース」 | 高スコアフィルタ |
| 「強気シグナル」 | トレーディングシグナルでフィルタ（long） |
| 「リアルタイムニュースを購読」 | WebSocket リアルタイム更新 |

---

## 利用可能なツール

| カテゴリ | ツール | 説明 |
|---------|--------|------|
| ディスカバリー | `get_news_sources` | 完全エンジンツリー — 4カテゴリ 220+ ソースとメタデータ |
| | `list_news_types` | フィルタ用ソースコードのフラットリスト |
| 検索 | `get_latest_news` | 220+ ソースから最新記事を取得 |
| | `search_news` | 全ソース横断キーワード検索 |
| | `search_news_by_coin` | 通貨別（BTC, ETH, SOL...）全ソース横断 |
| | `get_news_by_source` | 特定ソース指定（例：engine_type="news", news_type="Bloomberg"） |
| | `get_news_by_engine` | カテゴリ別：news, listing, meme, market |
| | `search_news_advanced` | 複合フィルタ：通貨 + キーワード + エンジンタイプ |
| AI | `get_high_score_news` | 高 AI 影響度スコア記事（0-100 スケール） |
| | `get_news_by_signal` | AI トレーディングシグナル別：long / short / neutral |
| Strategy | `get_strategy_list` | 現在のユーザーのストラテジー一覧：id、name、description、enabled、createdAt |
| | `get_strategy_hits` | ストラテジー ID で過去のトリガー履歴を取得 |
| Finance | `search_companies` | 候補を発見、または正確な canonical issuer、ticker、CIK、KRX コード、DART コード、typed identifier を解決 |
| | `get_company_info` | 1つの issuer を正確に解決し、SEC/DART filings、リサーチレポート、transcript、財務項目を一覧 |
| | `get_company_report_text` | 安定した report ID/type で、issuer に紐づく filing、リサーチレポート、transcript を取得 |
| | `get_key_market_events` | 主要マクロ日程と設定済み重点企業の決算イベントを照会 |
| | `get_politician_stock_activity` | 米国下院 PTR の公式株式取引開示を照会 |
| | `list_institution_managers` | 登録済み SEC Form 13F manager の識別情報と filing カバレッジを照会、保有明細は返さない |
| | `get_institution_stock_holdings` | 1つの manager の遅延 SEC Form 13F 株式保有開示を照会 |
| | `get_crypto_holdings` | 機関またはアドレスのウォレット可視オンチェーン保有証拠を照会 |
| | `get_crypto_holding_changes` | 隣接スナップショット間のオンチェーン保有変化を照会 |
| オプション | `get_unusual_option_contracts` | 米国株オプションの異常取引：出来高/建玉、プレミアム、IV 変化 |
| | `get_option_flow_alerts` | 大口オプション取引とスイープ（銘柄別または市場全体） |
| | `get_option_volatility` | インプライド・ボラティリティ：現在値、IV Rank、期間構造、履歴 |
| | `get_option_skew` | 指定満期のリスクリバーサル・スキュー履歴（10 または 25 デルタ） |
| | `get_option_summary` | 日次のコール/プット出来高、建玉、プレミアム、30 日平均比 |
| | `get_option_oi_change` | 建玉の増加または減少が最大の契約 |
| リアルタイム | `subscribe_latest_news` | WebSocket ライブフィード、通貨・エンジンタイプフィルタ対応 |

複数市場または同名企業では、まず `ambiguity_candidates[]` を確認し、正確な selector を1つだけ指定して再試行してください。MCP ツールは `canonical_issuer_id`、`ticker`、`cik`、`krx_stock_code`、`dart_corp_code`、または `identifier` + `identifier_type` + `market` を受け付けます。Raw HTTP 呼び出しでは汎用の `identifier` 形式を使ってください。例: `SEC:0002120882` は `identifier=0002120882, identifier_type=cik, market=US`、`DART:00164779` は `identifier=00164779, identifier_type=dart_corp_code, market=KR` に対応します。

> オプションツールは米国株が対象で、Max プランが必要です。

> 詳細な使用ガイドとサンプルについては、[ナレッジガイド](../knowledge/guide.md) をご覧ください。

---

## 設定

### API Token を取得

[https://app.newsliquid.com/mcp](https://app.newsliquid.com/mcp) で API Token を取得してください。

環境変数を設定：

```bash
# macOS / Linux
export OPENNEWS_TOKEN="<your-token>"

# Windows PowerShell
$env:OPENNEWS_TOKEN = "<your-token>"
```

| 変数 | 必須 | 説明 |
|------|------|------|
| `OPENNEWS_TOKEN` | **はい** | 6551 API Bearer トークン（https://app.newsliquid.com/mcp から取得） |
| `OPENNEWS_API_BASE` | いいえ | REST API URL のオーバーライド |
| `OPENNEWS_WSS_URL` | いいえ | WebSocket URL のオーバーライド |
| `OPENNEWS_MAX_ROWS` | いいえ | リクエストあたりの最大結果数（デフォルト: 100） |

プロジェクトルートの `config.json` もサポート（環境変数が優先）：

```json
{
  "api_base_url": "https://ai.6551.io",
  "wss_url": "wss://ai.6551.io/open/news_wss",
  "api_token": "<your-token>",
  "max_rows": 100
}
```

---

## ストラテジー履歴ツール

OpenNews API Token と対象サブスクリプションが必要です。[https://app.newsliquid.com/strategy](https://app.newsliquid.com/strategy) でストラテジーを作成・管理できます。

- `get_strategy_list(limit=20, page=1)`: `id`、`name`、`description`、`enabled`、`createdAt` を返します。
- `get_strategy_hits(strategy_id=42, limit=20, page=1)`: ストラテジー ID の過去トリガー履歴を返します。各項目は `strategy.triggered` と同じ news-like payload で、`strategy`、`coins`、`aiRating`、`source`、`description`、`relatedAddress`、メトリクスを含む場合があります。

Raw HTTP:

```bash
curl -s -H "Authorization: Bearer $OPENNEWS_TOKEN" \
  "https://ai.6551.io/open/strategy_list?page=1&limit=20"

curl -s -H "Authorization: Bearer $OPENNEWS_TOKEN" \
  "https://ai.6551.io/open/strategy_hits?strategyId=42&page=1&limit=20"
```

---

## WebSocket リアルタイム購読

**エンドポイント**: `wss://ai.6551.io/open/news_wss?token=YOUR_TOKEN`

`news_wss` は認証付き WebSocket ストリームです。クライアントから送る 3 種類の操作と、サーバーから届く 3 種類のイベントがあります。

| 方向 | メッセージ | 用途 |
|------|------------|------|
| Client -> Server | `ping` | 接続維持 |
| Client -> Server | `news.subscribe` | フィルタ付きでニュース更新を購読 |
| Client -> Server | `news.unsubscribe` | 現在の接続でニュース更新を停止 |
| Server -> Client | `pong` | ハートビート応答 |
| Server -> Client | `news.update` | 条件に一致した新規ニュース |
| Server -> Client | `news.ai_update` | AI 評価フィールド付きの新規ニュース |
| Server -> Client | `strategy.triggered` | ユーザー所有ストラテジーのヒット通知 |

`news.subscribe` は `news.update` と `news.ai_update` を制御します。`strategy.triggered` は認証済みユーザーに自動配信され、別の subscribe メソッドは不要です。

### ハートビート

クライアントはテキストフレームを送信します：

```text
ping
```

サーバーはテキストフレームを返します：

```text
pong
```

### ニュースを購読

クライアントが送信：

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

サーバーが返す：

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

**フィルタパラメータ**（すべてオプション）：
- `engineTypes`: エンジンタイプからニュースタイプコードへのマッピングオブジェクト
  - キー：エンジンタイプ（例：`"news"`, `"listing"`, `"meme"`, `"market"`）
  - 値：ニュースタイプコードの配列（例：`["Bloomberg", "Coindesk"]`）
  - 空配列 `[]` はそのエンジン下のすべてのニュースタイプを意味します
  - `list_news_types` ツールで利用可能なコードを取得できます
- `coins`: 通貨シンボルの配列（例：`["BTC", "ETH"]`）
  - 指定した通貨でニュースをフィルタ
  - 空配列 `[]` または省略で全通貨を受信
- `hasCoin`: ブール値、true の場合は通貨タグ付きニュースのみ受信

### 購読解除

クライアントが送信：

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "news.unsubscribe"
}
```

サーバーが返す：

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "success": true
  }
}
```

### サーバープッシュ - ニュース更新

フィルタに一致する新しいニュースがあると、サーバーがプッシュ：

```json
{
  "jsonrpc": "2.0",
  "method": "news.update",
  "params": {
    "id": "unique-article-id",
    "text": "記事のタイトルまたは内容",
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

### サーバープッシュ - AI ニュース更新

AI 分析付きニュース（購読している場合）：

```json
{
  "jsonrpc": "2.0",
  "method": "news.ai_update",
  "params": {
    "id": "unique-article-id",
    "text": "記事のタイトル",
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

**注意**：`coins` 配列内の各コインには個別の AI 評価が含まれます：
- `score`：このコインの影響スコア（0-100）
- `signal`：このコインのシグナル方向（long/short/neutral）
- `grade`：このコインのグレード（A+/A/B+/B/C）

トップレベルの `aiRating.score` は全コイン中の最高スコアを表します。

### サーバープッシュ - ストラテジートリガー

> **Max サブスクリプションが必要です。** [https://app.newsliquid.com/strategy](https://app.newsliquid.com/strategy) でストラテジーを作成・管理できます。

ユーザー定義のストラテジーがトリガーされた場合（例：価格アラート、キーワードマッチ）、サーバーがプッシュします：

```json
{
  "jsonrpc": "2.0",
  "method": "strategy.triggered",
  "params": {
    "id": 1234567890,
    "newsType": "strategy",
    "engineType": "market",
    "text": "BTC ファンディングレート 0.15%",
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
      "name": "BTC ファンディングレートアラート",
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

**ストラテジープッシュフィールド説明**：
- `id`：ニュース/イベント ID
- `engineType`：ソースエンジンタイプ（`market`、`news`、`onchain`）
- `text`：イベントの説明
- `coins`：関連コイン
- `ts`：イベントタイムスタンプ
- `strategy.id`：ユーザーストラテジー ID
- `strategy.name`：ストラテジー名
- `strategy.sourceType`：ストラテジーソースタイプ
- `strategy.soundId`：通知サウンド ID
- `strategy.bgColor`：通知背景色
- `strategy.metrics`：トリガーされた指標値と単位
- `aiRating`（オプション）：ニュースに AI スコアがある場合に存在：
  - `score`：影響スコア（0-100）
- `relatedAddress`（オプション）：関連ウォレットアドレス

**注意**：ストラテジートリガーイベントは NATS を通じてユーザーごとにプッシュされます。追加のサブスクリプションは不要で、接続後に自動的にそのユーザーのストラテジーイベントを受信します。

---

## データ構造

各記事：

```json
{
  "id": "unique-article-id",
  "text": "タイトル / 内容",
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
    "signal": "long"
  },
  "ts": 1708473600000
}
```

| AI フィールド | 説明 |
|-------------|------|
| `score` | 0-100 影響度スコア（トップレベル = 全コイン中の最高スコア） |
| `signal` | `long`（強気）/ `short`（弱気）/ `neutral` |
| `coins[].score` | 個別コインの影響度スコア（0-100） |
| `coins[].signal` | 個別コインのシグナル方向（long/short/neutral） |
| `coins[].grade` | 個別コインのグレード（A+/A/B+/B/C） |

---

<details>
<summary><b>その他のクライアント — 手動インストール</b>（クリックで展開）</summary>

> 以下のすべての設定で `/path/to/opennews-mcp` をローカルの実際のプロジェクトパスに、`<your-token>` を [https://app.newsliquid.com/mcp](https://app.newsliquid.com/mcp) から取得した Token に置き換えてください。

### Claude Desktop

設定ファイルを編集（macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`、Windows: `%APPDATA%\Claude\claude_desktop_config.json`）：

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

`~/.cursor/mcp.json` または Settings > MCP Servers：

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

`~/.codeium/windsurf/mcp_config.json`：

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

VS Code サイドバー > Cline > MCP Servers > Configure、`cline_mcp_settings.json` を編集：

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

`~/.continue/config.yaml`：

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

設定 > MCP サーバー > 追加 > タイプ stdio：Command `uv`、Args `--directory /path/to/opennews-mcp run opennews-mcp`、Env `OPENNEWS_TOKEN`。

### Zed Editor

`~/.config/zed/settings.json`：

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

### 任意の stdio MCP クライアント

```bash
OPENNEWS_TOKEN=<your-token> \
  uv --directory /path/to/opennews-mcp run opennews-mcp
```

</details>

---

## 互換性

| クライアント | インストール方法 | ステータス |
|-------------|-----------------|-----------|
| **Claude Code** | `claude mcp add` | ワンクリック |
| **OpenClaw** | Skill ディレクトリコピー | ワンクリック |
| Claude Desktop | JSON 設定 | 対応 |
| Cursor | JSON 設定 | 対応 |
| Windsurf | JSON 設定 | 対応 |
| Cline | JSON 設定 | 対応 |
| Continue.dev | YAML / JSON | 対応 |
| Cherry Studio | GUI | 対応 |
| Zed | JSON 設定 | 対応 |

---

## 関連プロジェクト

- [opentwitter-mcp](https://github.com/6551Team/opentwitter-mcp) - Twitter/X データ MCP サーバー

---

## 開発

```bash
cd /path/to/opennews-mcp
uv sync
uv run opennews-mcp
```

```bash
# MCP Inspector テスト
npx @modelcontextprotocol/inspector uv --directory /path/to/opennews-mcp run opennews-mcp
```

### プロジェクト構造

```
├── README.md
├── openclaw-skill/opennews/   # OpenClaw Skill
├── knowledge/guide.md         # 組み込みナレッジ
├── pyproject.toml
├── config.json
└── src/opennews_mcp/
    ├── server.py              # エントリポイント
    ├── app.py                 # FastMCP インスタンス
    ├── config.py              # 設定ローダー
    ├── api_client.py          # HTTP + WebSocket
    └── tools/                 # ツール
```

## ライセンス

MIT
