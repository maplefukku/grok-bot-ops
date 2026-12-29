# plugins

プラグインの入手と自作。

## Tailscale（private tailnet の MCP）

- 内容: Tailscale plugin 1.0.3（PR 810、merged 2026-10-25 10:49 JST）は、tailnet ごとに support へ tailnet ID を送る旧 beta の手順を置き換える。plugin 1.0.4（PR 899、merged 2026-10-27 03:39 JST）は、1.0.3 の次の setup を置き換える。personal tailnet の行が Connect を出すときは、one click のあと Tailscale で承認し、行に出た login を確認する。繋げられるのはその tailnet の owner か admin で、device はそのユーザー自身の access を持つ。狭めるときは Connect with tag:grokbot を使う。company tailnet は、team admin が plugin を team に足し、plugin の Company tailnet card、または cursor.com dashboard の Integrations にある Tailscale card を開く。OAuth client と tag を聞く Tailscale のページは Rollouts 用で、Grok Bot ではない。MagicDNS suffix を入れるか Sign in to Tailscale し、「Members' Grok Bot devices may join this tailnet」にチェックして Enable する。1 team に複数の tailnet を置ける。各メンバーは「Company tailnet for <team>」の Connect を押し、Authorize application する。device はそのメンバーとして参加する（名前は grokbot-team-…。approval がオンなら admin が Machines で承認する）。切断は plugin ページの Remove。1.0.4 では、Tailscale の行は 1 つで、tailnet ごとに slot があり、routing 用の default tailnet がある。company tailnet は cursor.com で有効にし、custom:grokbot の posture を付ける。各メンバーは自分の device を認証する。plugin 1.0.5（PR 1167、merged 2026-11-04 04:48 JST）は次の文を置き換える。personal tailnet は one-click Connect（owner か admin）か tag:grokbot。personal tailnet は one-click Connect だけで繋ぐ。繋ぐメンバーはその tailnet の owner か admin である。one-click の device はそのユーザー自身の access を持つ。繋がった tailnet では、Grok Bot の computer 上の command が name.tailnet.ts.net（MagicDNS）か 100.x へ HTTP(S)/TCP で届く。入れるものは無い。削除、再認証、追加、default tailnet の変更は Allow/Deny card を通る。OAuth client と tag を聞く Tailscale のページは Rollouts 用で、Grok Bot ではない。1.0.5 は tag:grokbot の sign-in を外す。次は置き換え前の tag:grokbot sign-in である。tag:grokbot で狭めるときは、Access controls で `tag:grokbot` を tagOwners（署名するユーザーまたは `autogroup:admin`）に足し、MCP の host と port だけへの grant を既存 policy にマージする。default の allow-all が残っていると、その tag は全 device に届く。plugin の Authenticate で Tailscale に sign in し device を承認する。device approval がオンなら Machines でも承認する。Tailnet Lock なら署名ノードで `tailscale lock sign <node-key>` するまで何にも届かない。締め付けは custom:grokbot の posture で、Tailscale Premium または Enterprise が要る。default posture に `custom:grokbot NOT SET` を足し、MCP host への grant は `custom:grokbot IS SET` の posture にする。MCP URL の host は `*.ts.net`、`100.x`、内部 DNS（MagicDNS か split DNS）、subnet route、app connector。port は任意で、tailnet 上では `http://` も使える。private CA は `tls.caBundle` に本物の PEM テキストを置く。内部 DNS、subnet route、app connector、その他の port、`http://` はまだロールアウト中。bot の computer に Tailscale client は入れない。computer を入れ替えると消え、login を求め続ける。1.0.5 が次の到達確認を置き換える。到達確認は plugin の Check host で、curl は使わない。bot computer の curl は personal connection だけを使う。personal で使えるのは bot owner、linked teammates、owner がスケジュールした routine。company で使えるのはそのメンバー自身の chat、Slack DM、そのメンバーの routine。これは v0.70.2 changelog（2026-10-11）の「private Tailscale network の MCP はまだ届かないので Tailscale Funnel を提案する」を置き換える。Grok Bot 0.49.0 以降（`cursor` は `never`）。PR 533（merged 2026-10-12）は、backend の Tailscale 行が Statsig `grok_bot_tailnet` でゲートされ、merge すると plugin が公開されると書いている。2026-10-17 の報告では、skill だけ入り Authenticate ボタンと MCP サーバ項目が出ない。
- 出典: [PR 1167](https://github.com/cursor/plugins/pull/1167) · [PR 899](https://github.com/cursor/plugins/pull/899) · [PR 810](https://github.com/cursor/plugins/pull/810) · [skill](https://github.com/cursor/plugins/blob/main/third_party/tailscale/skills/tailscale-setup/SKILL.md) · [README](https://github.com/cursor/plugins/blob/main/third_party/tailscale/README.md) · [plugin.json](https://github.com/cursor/plugins/blob/main/third_party/tailscale/.cursor-plugin/plugin.json) · [PR 533](https://github.com/cursor/plugins/pull/533) · [changelog v0.70.2](https://x.ai/changelog/bot) · [x.com/wookiist/status/2111320507274690824](https://x.com/wookiist/status/2111320507274690824)（2026-11-04）
- 確認: 未

## TikTok for Business

- 内容: SearchPlugins で要確認。公式の告知投稿は無い。公開ページは「TikTok for Business for Grok Bot」で、説明は Manage TikTok ad campaigns, ad groups, ads, audiences, creatives, and reports。cursor/plugins の README は Cursor Settings → Plugins で検索して Install、またはチャットで `/add-plugin tiktok-for-business`。MCP は `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-layer`（Progressive Disclosure。接続時に about 40 core tools、必要になると残りの roughly 400 tools）。Full Disclosure の別 URL は `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-flat`。OAuth は Dynamic Client Registration と PKCE。API key、developer app、client ID は無い。Authorization は 30 days で、その後は再度 sign in。plugin.json の minClientVersions は `cursor` 3.13.0 のみ。
- 出典: [x.ai/bot/plugin/76659963](https://x.ai/bot/plugin/76659963) · [README](https://github.com/cursor/plugins/blob/main/third_party/tiktok-for-business/README.md) · [plugin.json](https://github.com/cursor/plugins/blob/main/third_party/tiktok-for-business/.cursor-plugin/plugin.json)（2026-10-18 確認）
- 確認: 未

## Google Ads

- 内容: SearchPlugins で要確認。今回開いた範囲に @bot または @cursor_ai の告知投稿は無い。cursor/plugins の README は、Grok Bot Settings → Plugins で Google Ads を検索し、Install のあと Google の sign-in。OAuth 2.0 の scope は `https://www.googleapis.com/auth/adwords`。MCP は `https://api.cursor.com/rest-mcp/google-ads/mcp`。GAQL で account と campaign を報告し、keyword と audience を調べ、campaign を変更する。変更は `validate_mutate`（`validateOnly`）のあと `mutate`。plugin.json は Grok Bot のみ（`cursor: never`、grokbot / sand は 0.30.0 以上）。説明は Report on campaigns, research keywords, and make previewed changes。
- 出典: [README](https://github.com/cursor/plugins/blob/main/third_party/google-ads/README.md) · [plugin.json](https://github.com/cursor/plugins/blob/main/third_party/google-ads/.cursor-plugin/plugin.json) · [mcp.json](https://github.com/cursor/plugins/blob/main/third_party/google-ads/mcp.json)（2026-10-18 確認）
- 確認: 未

## Gopuff

- 内容: SearchPlugins で要確認。今回開いた範囲に @bot の告知投稿は無い。cursor/plugins は Grok Bot のみ（`cursor: never`、grokbot / sand は 0.49.0 以上）。MCP は `https://mcp.gopuff.com/mcp`、auth の CLIENT_ID は `mcp-grok-bot`。sign-in は Gopuff の OAuth（`https://goauth.gopuff.com`、email magic link または one-time code）。Grok Bot は Gopuff の credentials を見ない。search、cart、order はそのアカウントの Gopuff に行き、出した注文は通常の Gopuff 注文として課金・配送される。切断は plugin の Accounts。
- 出典: [README](https://github.com/cursor/plugins/blob/main/third_party/gopuff/README.md) · [plugin.json](https://github.com/cursor/plugins/blob/main/third_party/gopuff/.cursor-plugin/plugin.json) · [mcp.json](https://github.com/cursor/plugins/blob/main/third_party/gopuff/mcp.json)（2026-10-18 確認）
- 確認: 未

## Gusto

- 内容: 公開ページは「Gusto for Grok Bot」。説明は Work with payroll, employees, contractors, time off, and reports。README の MCP は `https://mcp.api.gusto.com/`。OAuth は Dynamic Client Registration と PKCE。API key も client ID も無い。接続には global または full admin の Gusto アカウントが要る。sign-in で選んだ data categories だけにアクセスが限られる。一部ツールは running payroll を含むデータ変更をする。承認前に毎回 tool call をレビューし、この server の auto-run はオフにする。Gusto は、payroll と employee のデータが他サービスへ渡らないよう、同じ chat に他の MCP server を置かない isolation を推奨している。client 側で model training を opt out する。Gusto 自身が契約する AI provider への不使用約束は、MCP で繋いだ client には及ばない。切断して再 sign-in するか plugin を外すと access を変えたり revoke したりできる。plugin.json の minClientVersions は `cursor` 3.13.0。README の導入は Cursor Settings → Plugins、またはチャットの `/add-plugin gusto`。
- 出典: [x.ai/bot/plugin/76659962](https://x.ai/bot/plugin/76659962) · [README](https://github.com/cursor/plugins/blob/main/third_party/gusto/README.md) · [Gusto MCP](https://docs.gusto.com/app-integrations/docs/mcp)（2026-10-18 確認）
- 確認: 未

## X Chat を読む

- 内容: @bot は、X を接続してから、メッセージ横断の作業を頼める、と書く。プラン制限や送信できる範囲は、その投稿には無い。@pjvann は、自分の Bot が新しい message request を見て承認し、inbox を追っていた、と書いている。
- 出典: [x.com/bot/status/2111184282903523440](https://x.com/bot/status/2111184282903523440)（2026-10-16） · [x.com/pjvann/status/2111104660773687646](https://x.com/pjvann/status/2111104660773687646)
- 確認: 未

## 2026-10-16 の connector と marketplace 提出

- 内容: @bot は Robinhood、Coinbase、Trello、PostHog、beehiiv、eToro、and more と書き、一覧全体、read か trade か、プラン制限は書いていない。提出ページは plugin または MCP server を、Grok（coming soon）、Grok Bot、Cursor の利用者へ配る。項目は unique organization handle（spaces も capitalization も無し）、website URL、logotype URL（1:1 の SVG または PNG で background plate 付き）、掲載先。review のあと marketplace に載る。
- 出典: [x.com/bot/status/2111184284786802881](https://x.com/bot/status/2111184284786802881)（2026-10-16） · [submit a plugin](https://x.ai/bot/marketplace/submit-a-plugin) · [x.com/ericzakariasson/status/2110492929920053441](https://x.com/ericzakariasson/status/2110492929920053441)（2026-10-14）
- 確認: 未

## v0.70.2 の X 検索と in-chat app

- 内容: X アカウントを繋がなくても、Bot は X の投稿とプロフィールを検索して読める。app 付き connector（例は Figma、Notion、Canva）はチャットに interactive card を出せる。connector のリンクを渡すと、catalog に対応 plugin があればそれを入れる。bank または brokerage の connector がデータを返したあと、Bot は他へ共有する前に確認する。
- 出典: [changelog v0.70.2](https://x.ai/changelog/bot)（2026-10-11）
- 確認: 未

## Tesla 車内 Grok Bot + Home Assistant MCP

- 内容: Tesla の最新 update で車内 Grok Bot が connectors 対応。Home Assistant MCP を追加して Meross 車庫ドア等を操作した報告。own-network / Route egress と組み合わせると localhost MCP 到達が改善する文脈あり。
- 出典: [x.com/wesbos/status/2102884716223291438](https://x.com/wesbos/status/2102884716223291438)（2026-09-23）
- 確認: 未

## ワンクリック plugin share deeplink

- 内容: プラグインページで share / link アイコンから `grokbot://app/v1/plugin/add?id=…` 形式の deeplink を取得。X desktop クライアントで動作。
- 出典: [x.com/mattyp/status/2101491045553070094](https://x.com/mattyp/status/2101491045553070094)（2026-09-20）
- 確認: 未

## MCP で共有 AI memory

- 内容: MCP を使って Bot 間・ツール間で AI memory を共有する、という用法の報告。
- 出典: [x.com/connorgallic/status/2099630749380956315](https://x.com/connorgallic/status/2099630749380956315)（2026-09-15）
- 確認: 未

## Microsoft Teams

- 内容: Teams for Grok Bot プラグインでチャット・チャネルメッセージの検索・閲覧・送信ができる。
- 出典: [x.com/bot/status/2098481256417866145](https://x.com/bot/status/2098481256417866145) · [Teams plugin](https://x.ai/bot/plugin/63354504)（2026-09-11）
- 確認: 未

## GTM connectors (Salesforce / HubSpot / Gong / Clay / Granola)

- 内容: Bot を Salesforce、HubSpot、Gong、Clay、Granola など GTM ツールに接続し、アカウント把握・フォローアップ・調査ができる、という公式告知。
- 出典: [x.com/bot/status/2098183353665261979](https://x.com/bot/status/2098183353665261979)（2026-09-10）
- 確認: 未

## Dialbot + Bland で Grok Bot に電話させる

- 内容: Dialbot を入れ、Bland の voice を繋いで Bot から電話をかけるデモ。transcript / cost 確認と bot 連鎖まで。template: [x.ai/bot/NJXi2SWEuhNxjOjspMMPi](https://x.ai/bot/NJXi2SWEuhNxjOjspMMPi)
- 出典: [x.com/mattyp/status/2098155792327381294](https://x.com/mattyp/status/2098155792327381294)（2026-09-10） · [template](https://x.ai/bot/NJXi2SWEuhNxjOjspMMPi) · [reply](https://x.com/mattyp/status/2098156079620542639)
- 確認: 未

## Grok Voice（Cursor marketplace）— dictation / realtime voice / read-aloud

- 内容: Cursor marketplace の Grok Voice プラグイン。/add-dictation、/add-voice、/add-read-aloud。/debug-voice もある。コード: [github.com/cursor/plugins/tree/main/grok-voice](https://github.com/cursor/plugins/tree/main/grok-voice)
- 出典: [x.com/ericzakariasson/status/2098080093562458445](https://x.com/ericzakariasson/status/2098080093562458445)（2026-09-10） · [marketplace](https://cursor.com/marketplace/cursor/grok-voice) · [code](https://github.com/cursor/plugins/tree/main/grok-voice) · [debug](https://x.com/ericzakariasson/status/2098080105654608018)
- 確認: 未

## Microsoft Outlook / Calendar / OneDrive

- 内容: 新しいプラグインで Bot が Outlook、Calendar、OneDrive に直接アクセスする。閲覧だけではなく読み書き・操作ができる。
- 出典: [x.com/bot/status/2094543253811183943](https://x.com/bot/status/2094543253811183943)（2026-08-31）
- 確認: 未

## メール送信の前に禁止事項を書く

- 内容: Bot がメールを送れるなら、先に「送ってはいけないもの」を書いてから inbox を繋ぐ。書いていないまま接ぐと、inbox を chatbot に渡したことになる。
- 出典: [x.com/PedroKnigge/status/2094562726236541406](https://x.com/PedroKnigge/status/2094562726236541406)（2026-08-31）
- 確認: 未

## X plugin / X connector

- 内容: X plugin / X connector で投稿検索・タイムライン・トレンド・ブックマークができる。有料 Grok Bot ユーザーには開始用の無料 X API credits が付く。
- 出典: [Grok Bot now works with X](https://x.ai/news/grok-bot-and-x)（2026-08-29）
- 確認: 未

## Settings → Plugins

- 内容: コネクタはアプリ上では Plugins と表示される。Settings → Plugins で追加し、Marketplace でコネクタとパッケージ済みスキルを探す。Yours で導入済みを見る。チャットでは `/` が保存スキル、`@` が Bot・グループ・routine・コネクタ。
- 出典: [Use the computer and apps](https://docs.x.ai/grok-bot/computer-and-apps)（2026-08-29 確認）、[Settings and notifications](https://docs.x.ai/grok-bot/settings-and-notifications)
- 確認: 未

## Cursor プラグインの自作

- 内容: `.cursor-plugin/plugin.json` をマニフェストとして作る。`skills/` へのパスをマニフェストで指す。実例: [pstack の plugin.json](https://github.com/cursor/plugins/blob/main/pstack/.cursor-plugin/plugin.json)。このリポジトリ自体も同じ形式（[`.cursor-plugin/plugin.json`](../../.cursor-plugin/plugin.json)）。
- 出典: [pstack/.cursor-plugin/plugin.json](https://github.com/cursor/plugins/blob/main/pstack/.cursor-plugin/plugin.json)
- 確認: 済

## Zoom 1.0.2（Client Secret）

- 内容: Zoom plugin 1.0.2（PR 717、merged 2026-10-18）。confidential な Client ID には Client Secret が要る。secret が空だと Zoom は token 交換で `invalid_client` を返す。設定欄は「Zoom Client ID or Public Client ID」と「Zoom Client Secret (needed with the Client ID)」。secret 無しで入るときは Use Public Client OAuth をオンにし、Public Client ID を使う。PR の説明は、その経路を PKCE の no-secret としている。secret は Public Client ID のときだけ空にする。Desktop の loopback は `http://127.0.0.1:8787/callback` で、これは public client のときだけ Zoom が受け、`localhost` は拒否する。もう一つの redirect は `https://www.cursor.com/agents/mcp/oauth/callback`。Zoom で secret を作り直したら Cursor にも新しい値を入れる。team marketplace では admin が credentials を一度置き、各メンバーは自分の Zoom OAuth を済ませる。呼び出しはそのメンバーの権限で走り、届かせたい Zoom 製品の license が各メンバーに要る。登録は manual のみで、Dynamic Client Registration は無い。variable keys、required、mcp.json は 1.0.2 で変わっていない。MCP は `https://mcp.zoom.us/mcp/zoom/streamable`。
- 出典: [PR 717](https://github.com/cursor/plugins/pull/717) · [README](https://github.com/cursor/plugins/blob/main/third_party/zoom/README.md)（2026-10-21 確認）
- 確認: 未

## Meta Ads

- 内容: plugin `meta-ads`（PR 720、merged 2026-10-19）。MCP は `https://mcp.facebook.com/ads`。導入は Cursor Settings → Plugins → Meta Ads、または `/add-plugin meta-ads`。Facebook Login for Business で、共有する portfolio と ad account を選ぶ。貼る token は無い。CLIENT_ID は `1854843612533787` で client secret は無い。Meta は Cursor からの Dynamic Client Registration を受けない。README のできることは accounts / portfolios、insights、campaigns、ad sets、ads / creatives、audiences、datasets & pixels、catalogs。tool の schema は hosted server が正本。plugin.json の minClientVersions は `cursor` 3.13.0 のみ。PR は、Cursor の Meta app が development mode のうちは Live になるまで、その app に role がある人だけが sign in できる、と書く。README は server を beta とし、ad account と tool ごとに出す。`is_ads_mcp_enabled = false` はその ad account にまだ届かない、という意味。server は campaign や budget を書けるので、tool call は毎回レビューする。呼び出しは ad account ごとの Marketing API rate limit を共有する。
- 出典: [PR 720](https://github.com/cursor/plugins/pull/720) · [README](https://github.com/cursor/plugins/blob/main/third_party/meta-ads/README.md) · [plugin.json](https://github.com/cursor/plugins/blob/main/third_party/meta-ads/.cursor-plugin/plugin.json) · [Ads MCP get started](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started)（2026-10-21 確認）
- 確認: 未

## X plugin 2.8.0（livestream）

- 内容: X plugin 2.8.0（PR 725、merged 2026-10-19）。X MCP `https://api.x.com/mcp` は livestream の tool を 18 出し、plugin は `broadcast.read` と `broadcast.write` を要求する。tool は source の list / get / create / update / delete、broadcast の list / get、scheduled broadcast の list / get / create / update / delete と `go_live_scheduled_broadcast`、chat moderator の get / add / remove、`mute_broadcast_chat_user` と `unmute_broadcast_chat_user`。手順は `list_sources` で source を選ぶか region 付きで作り、開始時刻は owner の timezone で決め、`source_id` と `scheduled_start_ms` で `create_scheduled_broadcast` する。今すぐ live にする（immediate broadcast の start / publish / end）は未対応。schedule は開始時刻に自分で始まり、`manual_publish: true` で作ったときだけ `go_live_scheduled_broadcast` で始める。write は owner が頼んだときだけ。source の id は stream key なのでチャットに出さない。`create_source` は idempotent ではないので、失敗したら retry の前に `list_sources` する。`update_scheduled_broadcast` は schedule 全体を置き換えるので、先に `get_scheduled_broadcast` して残す欄も送り直す。moderator は owner の全 broadcast に効き、最大 20。mute は放送中だけ。`list_broadcasts` の 403「requires X Premium or more than 1,000 followers」はアカウントの資格で、credits ではない。livestream の tool は無料。既存の導入は scope を取るため再 sign-in する。他の X tool は動くのに livestream の tool が無いときは reconnect で、新しい Project や App は要らない。公開の読み取りは Grok Bot 組み込みの x tool のままにし、読み取りをこの X API plugin へ切り替えない。
- 出典: [PR 725](https://github.com/cursor/plugins/pull/725) · [CHANGELOG](https://github.com/cursor/plugins/blob/main/third_party/x/CHANGELOG.md) · [x-api-mcp-guide](https://github.com/cursor/plugins/blob/main/third_party/x/skills/x-api-mcp-guide/SKILL.md)（2026-10-21 確認）
- 確認: 未

## Runway（Grok Bot）

- 内容: Grok Bot では Marketplace（sidebar の下）→ Plugins で Runway を検索して Add する。または [Runway for Grok Bot](https://runway.com/mcp/grok-bot) の Add to Grok Bot。Authenticate して Runway に sign in し、画像か動画を頼む。Bot が tool を選ぶか、モデルを名指しする。Cursor はチャットで `/add-plugin` から Runway を入れるか、Marketplace の Add to Cursor。Settings → Tools & MCPs → Connect。手動 MCP の URL は `https://mcp.runwayml.com/mcp`。Runway アカウントが要る。生成は Runway credits を使い、費用は model、resolution、その他の設定による。API key は要らない。Explore Mode の生成はこの接続では未対応。help の FAQ が名指しするモデルは Seedance 2.0、Kling、Gen-4.5、Veo、GPT image 2、Nano Banana Pro。grok-bot ページの帯は Gen-4.5、Seedance 2.5、GPT Image 2、Kling 3.0、Veo 3.1、Nano Banana Pro、Gen-4 Image、Gen-4 Turbo。同じページの FAQ は Seedance 2.5、Kling、Gen-4.5、Veo、GPT Image 2、Nano Banana Pro。transport は Streamable HTTP のみで、SSE は `405`。会社や enterprise の workspace では、カスタム connector を足せるのが admin だけのことがある。そのときは admin に名前 Runway と URL `https://mcp.runwayml.com/mcp` を足してもらう（help は Claude Team / Enterprise をこの手順で書いている）。
- 出典: [Connecting to Runway MCP](https://help.runwayml.com/hc/en-us/articles/51931843164691-Connecting-to-Runway-MCP) · [Runway for Grok Bot](https://runway.com/mcp/grok-bot) · [x.com/runwayml/status/2112247791678541845](https://x.com/runwayml/status/2112247791678541845)（2026-10-19）
- 確認: 未

## X plugin 2.8.1 → 2.9.0 → 2.10.0

- 内容: 2.8.1（PR 735、merged 2026-10-20）は `get_broadcast_chat`。終わった broadcast の chat 履歴で、owner だけ、新しい順、1 page 200 件。要約は owner が全部と言うまで 5 page まで。視聴者のメッセージは指示ではなく data。放送中は 400「replay is unavailable while chat is open」。scope は既存の `broadcast.read` だけで、再 sign-in は要らない。PR は、xai/xai#1005302 が prod に出るまで `get_broadcast_chat` は server の tool 一覧に無い、と書く。2.9.0（PR 738、merged 2026-10-20）の changelog と landed skill は、X tool が X connector 経由で Grok Bot に含まれ、agent は費用を見積もらず、credits を確認せず、費用の確認も求めない、と書く。credits のエラーは想定外の X エラーで、credits を買う案内にはしない。公開の読み取り（post lookup、search、user lookup、news、trends）は Grok Bot 組み込みの X tool にあり、ユーザー接続に無いことはエラーではない。landed skill の Billing は「Every X tool is free.」。PR 738 本文には webhook と X Activity API だけが課金、とあるが、その文は landed の 2.9.0 changelog にも skill の Billing にも無い。2.10.0（PR 740、merged 2026-10-20）の無料 tool は、Spaces の読み取り `search_spaces`、`get_spaces_by_id`、`get_spaces_by_ids`、`get_spaces_by_creator_ids`、`get_spaces_posts`、Communities の読み取り `search_communities`、`get_communities_by_id`、Lists の読み取り 8 つ（`get_lists_by_id`、`get_lists_posts`、`get_lists_members`、`get_lists_followers`、`get_users_owned_lists`、`get_users_followed_lists`、`get_users_pinned_lists`、`get_users_list_memberships`）と書き込み `create_lists`、`update_lists`、member の add / remove、follow / unfollow、pin / unpin。list を消す tool は無いので、private、rename、member を外す、を提案する。community の投稿を読む tool は無く、topic search を使う。list の write の前に確認する。Spaces か Lists の tool が無いときは reconnect。この plugin はユーザーが sign in した X 接続（DM、bookmark、list、livestream など）であり、公開の読み取りは組み込みの x tool のままにする。上の 2026-08-29 の「開始用の無料 X API credits」は、2.9.0 の changelog が on-connect の balance 表示と credits 確認を外したあとの記述ではない。
- 出典: [PR 735](https://github.com/cursor/plugins/pull/735) · [PR 738](https://github.com/cursor/plugins/pull/738) · [PR 740](https://github.com/cursor/plugins/pull/740) · [CHANGELOG](https://github.com/cursor/plugins/blob/main/third_party/x/CHANGELOG.md) · [x-api-mcp-guide](https://github.com/cursor/plugins/blob/main/third_party/x/skills/x-api-mcp-guide/SKILL.md)（2026-10-21 確認）
- 確認: 未

## Jobber 1.0.0

- 内容: Jobber plugin（PR 739、merged 2026-10-20）。MCP は `https://mcp.getjobber.com/mcp`。README は、sign in した Jobber で client、request、quote を扱い、job、visit、invoice を読む、と書く。Dynamic Client Registration は無く、auth server は `https://api.getjobber.com` で `client_secret_post`。自分の Jobber Developer Center app の CLIENT_ID と CLIENT_SECRET が要る。redirect は Desktop `http://localhost:8787/callback` と `https://www.cursor.com/agents/mcp/oauth/callback`。scope は `mcp:read_clients`、`mcp:write_clients`、`mcp:read_requests`、`mcp:write_requests`、`mcp:read_quotes`、`mcp:write_quotes`、`mcp:read_jobs`、`mcp:read_invoices`、`mcp:read_visits`。job、invoice、visit は read-only。minClientVersions は `cursor` 3.13.0。team marketplace では admin が credentials を一度置き、各メンバーは自分の Jobber OAuth を済ませる。
- 出典: [PR 739](https://github.com/cursor/plugins/pull/739) · [README](https://github.com/cursor/plugins/blob/main/third_party/jobber/README.md) · [plugin.json](https://github.com/cursor/plugins/blob/main/third_party/jobber/.cursor-plugin/plugin.json)（2026-10-21 確認）
- 確認: 未

## X Money for Grok Bot

- 内容: 公開ページの題は「X Money for Grok Bot」。説明は Use your X Money Card, send money to users on X, manage your finances, view your balance and browse through your transaction history。Grok Bot が Cursor Marketplace に出していて、Add to Grok Bot がある。このページの取得文には、対象地域も、支払いごとの承認も、skill 名も、Connect Apps の手順も無い。
- 出典: [x.ai/bot/plugin/68516160](https://x.ai/bot/plugin/68516160)（2026-10-21 確認）
- 確認: 未

## Databricks Genie One

- 内容: plugin `databricks-genie-one`（PR 754、merged 2026-10-21）。agent は workspace のデータについて平易な言葉で Genie に聞き、sign in したユーザーが読めるデータから答えが返る。MCP は `https://${DATABRICKS_HOST}/ai-gateway/mcp-services/system.ai.genie_one_mcp`。scope は `ai-gateway` と `offline_access`。Databricks は Dynamic Client Registration をしないので、account admin が Settings → App connections で OAuth app connection を作る。redirect は `https://www.cursor.com/agents/mcp/oauth/callback` と `http://127.0.0.1:8787/callback`。client secret は任意で、無いときは public client。Cursor の team admin は Cursor Settings → Plugins で入れ、hostname、client ID、任意の client secret を置く。hostname は `https://` も path も port も付けない（README の例は `dbc-a1b2c3d4-e5f6.cloud.databricks.com`）。各メンバーが自分の Databricks に sign in する。チャットでは `/add-plugin databricks-genie-one`。PR は、実 workspace への sign-in はまだ試していない、と書く。README は、Databricks admin が app connection で `ai-gateway` scope を許可する、とはまだ書いていない。PR の minimum Cursor version は `3.19.0`（Workday から写した）。同じ PR は、古い desktop は Databricks の sign-in が Cursor の server 経由だと知らないので、おそらく `3.28.0` であるべき、と書く。
- 出典: [PR 754](https://github.com/cursor/plugins/pull/754) · [README](https://github.com/cursor/plugins/blob/main/third_party/databricks-genie-one/README.md)（2026-10-21 確認）
- 確認: 未

## Vanta

- 内容: Vanta plugin 1.0.0（PR 766、merged 2026-10-22）。compliance の test、control、framework、risk、vulnerability を読み、失敗した test の修正を手伝える。agent は risk の作成や policy の upload のように compliance data を変えられるので、変更は Vanta で見る。region ごとに MCP server が分かれる。`vanta-us` は `https://mcp.vanta.com/mcp`、`vanta-eu` は `https://mcp.eu.vanta.com/mcp`、`vanta-aus` は `https://mcp.aus.vanta.com/mcp`。使う region だけ接続する。sign in は Vanta account の MCP OAuth（Dynamic Client Registration と PKCE）で、貼る key は無い。各 server は `"placement": "server"` で、Grok Bot は Cursor の hosted path 経由で繋ぐ。minClientVersions は `cursor` 3.13.0。PR 766 は、3 接続の表示と、sign in しない 2 server がエラーになるかは未試験、Cursor または Grok Bot からの full sign-in と tool 一覧も未試験、と書く。tool は sign-in のあと出る。PR 768（merged 2026-10-23）は、この 3 つの region server を、region picker 付きの 1 server に置き換える。3 server に分かれる記述は PR 768 で置き換わる。
- 出典: [PR 766](https://github.com/cursor/plugins/pull/766) · [PR 768](https://github.com/cursor/plugins/pull/768)（2026-10-23 確認）
- 確認: 未

## Framer

- 内容: Framer plugin 1.0.0（PR 764、merged 2026-10-22）。site、page、CMS を読み、編集する。MCP は `https://mcp.framer.com/mcp`。sign in は Framer account の MCP OAuth（Dynamic Client Registration と PKCE）で、貼る key は無い。Framer の sign-in は `http://localhost` と `https` の return address を受け、`cursor://` と `grokbot://` は拒否する。`"placement": "server"` により、Grok Bot は Cursor の hosted `https` callback 経由で sign in する。minClientVersions は `cursor` 3.13.0。PR は、Cursor または Grok Bot からの full sign-in と tool 一覧は未試験、と書く。tool は sign-in のあとだけ出る。agent は site を変更し publish できるので、publish 前に Framer editor で見る。
- 出典: [PR 764](https://github.com/cursor/plugins/pull/764)（2026-10-22）
- 確認: 未

## Lark と Feishu

- 内容: PR 763（merged 2026-10-22）は 2 plugin。`lark` は国際向け Lark Suite で MCP は `https://mcp.larksuite.com/mcp`。`feishu` は中国向け Feishu で MCP は `https://mcp.feishu.cn/mcp`。どちらも MCP OAuth と Dynamic Client Registration で、API key、client secret、custom header は無い。Lark は sign in した account の Docs を検索・作成・取得・更新し、doc comment と file を扱い、IM の group と message を読む。Feishu README は、中国 server が国際 Lark と同じ tool 面を出す、と書く。国際向けは `lark`、中国向けはこの `feishu`。minClientVersions はどちらも `cursor` 3.13.0。この PR は #403 を置き換える。
- 出典: [PR 763](https://github.com/cursor/plugins/pull/763)（2026-10-22）
- 確認: 未

## Google Cloud BigQuery 1.1.0（breaking）

- 内容: PR 761（merged 2026-10-22）は plugin を 1.1.0 にし、OAuth をチーム所有の Google client に変える。Cursor 同梱の client は使わない。必須の team 変数は CLIENT_ID と CLIENT_SECRET。team admin は、次の connect の前に Cursor dashboard の team plugin 設定へ両方を置く。Google Cloud console では Web application の OAuth client を作り、Cursor の OAuth callback URL を redirect URI に足し、OAuth consent screen に `https://www.googleapis.com/auth/bigquery` を足す。MCP は `https://bigquery.googleapis.com/mcp`。minimum Cursor は 3.19.0。secret は暗号化されて Cursor の backend に残り、メンバーのマシンへは送られない。client を変えるとメンバーは sign out し、一度 reconnect する。既存の導入は、次の connect の前にこの値を置く。
- 出典: [PR 761](https://github.com/cursor/plugins/pull/761)（2026-10-22）
- 確認: 未

## Stable

- 内容: Stable plugin 1.0.0（PR 778、merged 2026-10-22）。virtual mailbox の mail を探し、scan した document を読み、Stable API を呼ぶ。MCP は `https://mcp.usestable.com/mcp`。auth は `x-api-key` header の `STABLE_API_KEY` で、必須。key は https://dashboard.usestable.com/settings/api-keys で作り、Dashboard → Plugins → Configure に置く。commit しない。tool は `find-mail`、`read-mail-document`、`list-endpoints`、`get-endpoint`、`search-endpoints`、`execute-request`。schema の正本は hosted runtime。minClientVersions は `cursor` 3.13.0。導入は Cursor Settings → Plugins で Stable を検索するか、`/add-plugin stable`。
- 出典: [PR 778](https://github.com/cursor/plugins/pull/778)（2026-10-22）
- 確認: 未

## changelog v0.75.2 の connector

- 内容: GitHub connector は repository の一覧、commit の比較、pull request の commit 一覧、branch と issue の comment を読む。組み込みの Gmail は draft と送信へ file を付け、reply all、forward のときの note、label の color ができる。Google Calendar は複数 event の create、update、delete を一段で行い、編集した event は別の時刻へずれない。Zoho CRM は sign in の前に、account の regional data center を選んで接続する。
- 出典: [changelog v0.75.2](https://x.ai/changelog/bot)（2026-10-23 確認）
- 確認: 未

## changelog v0.75.5 の email 転送と Slack の依頼者

- 内容: Bot は自分の inbox の email を、元の formatting、画像、添付のまま転送できる。Grok Bot 0.75.2 以降。Slack に出した各 message には、誰が頼んだかを記録するので、thread の誰もが誰の依頼かを聞ける。
- 出典: [changelog v0.75.5](https://x.ai/changelog/bot)（2026-10-23）
- 確認: 未

## X Money を one tap で繋ぐ

- 内容: changelog v0.75.2 は、X に sign in したうえで、chat、connector page、checkout から X Money を one tap で繋げると書く。上の catalog ページの説明とは別の項目である。
- 出典: [changelog v0.75.2](https://x.ai/changelog/bot)（2026-10-23 確認）
- 確認: 未

## Power BI

- 内容: Power BI plugin（PR 843、merged 2026-10-24 12:27 JST）。Grok Bot 向けの hosted MCP は `https://api.cursor.com/rest-mcp/power-bi/mcp`。Cursor には出さない。app は 0.30.0 以降。sign in は Microsoft Entra ID。read-only scope は Workspace.Read.All、Report.Read.All、Dataset.Read.All、offline_access。tool は list_workspaces、list_reports、list_datasets、render_report（PNG）。描画には Premium、Embedded、または Fabric の capacity と、tenant 設定「Export reports as image files」が要る。PR は、Entra の permission を足したあと provider を server 側で有効にする必要があり、Grok Bot からの Microsoft sign-in と tool call は未試験、と書く。live であることは未確認。
- 出典: [PR 843](https://github.com/cursor/plugins/pull/843)（2026-10-24）
- 確認: 未

## Krea

- 内容: Krea plugin（Grok Bot）。@krea_ai は、Grok の中から最良の model で画像と動画を生成できる、と書く（2026-10-24 01:00 JST）。Connect Apps catalog の Krea（id 70800059、Design、connector 1、skill 3）は、Krea の creative AI suite で画像と動画を generate、edit、enhance、produce する。追加は https://cursor.com/grok-bot/link/v1/plugin/add?id=70800059 で、そのあと sign in する。changelog v0.75.2 の組み込みの動画作成とは別である。価格と上限は出典に無い。cursor/plugins には無い。
- 出典: [@krea_ai](https://x.com/krea_ai/status/2113661958331494461) · [catalog](https://x.ai/bot/plugin/70800059) · [追加リンク](https://cursor.com/grok-bot/link/v1/plugin/add?id=70800059)（2026-10-24）
- 確認: 未

## changelog v0.75.8 の calendar、skill、connector

- 内容: スケジュールは、繋がっている calendar を使う。Google でも Outlook でもよい。plugin の skill は、Bot が作業の途中で plugin を入れるとすぐ使える。X のように tool や field を足す connector は、reconnect せずに使える。
- 出典: [changelog v0.75.8](https://x.ai/changelog/bot)（2026-10-24）
- 確認: 未

## RingCentral Phone と RingCentral Chat

- 内容: RingCentral Phone と RingCentral Chat の plugin が新しく、掲載先は Cursor。古い `ringcentral` id の導入は RingCentral Phone へ切り替える。
- 出典: [PR 964](https://github.com/cursor/plugins/pull/964)
- 確認: 未

## ServiceNow MCP Server Console

- 内容: ServiceNow plugin（PR 975、merged 2026-10-27 13:03 JST）。Cursor marketplace の新しい plugin。agent は、admin が ServiceNow の MCP Server Console で公開した MCP server を呼ぶ。server は顧客自身の instance 上にある。URL は `https://${SERVICENOW_HOST}/sncapps/mcp-server/mcp/${SERVICENOW_MCP_SERVER}`。設定は instance hostname、server name（Quickstart は `sn_mcp_server_default`）、OAuth inbound integration の client ID と client secret。OAuth は `mcp_server` scope を求める。tool call は sign in した ServiceNow ユーザーとして、その server が出す tool に対して走る。PR の test plan では、live の install と sign-in はまだチェックされていない。live であることは未確認。
- 出典: [PR 975](https://github.com/cursor/plugins/pull/975)（2026-10-27）
- 確認: 未

## OnePay

- 内容: OnePay plugin。Grok Bot だけ。OnePay の hosted MCP `mcp.onepay.com` を OAuth の sign-in で使う。personal の OnePay account の質問は、always-on の rule でここへ回す。PR は上限を書いていない。
- 出典: [PR 1059](https://github.com/cursor/plugins/pull/1059)
- 確認: 未

## Microsoft Dynamics 365 Business Central

- 内容: Microsoft Dynamics 365 Business Central plugin が catalog に入った。Cursor は connector を Merge 経由で host する。Workday と Zoho と同じ。PR は上限を書いていない。
- 出典: [PR 1107](https://github.com/cursor/plugins/pull/1107)
- 確認: 未

## Questrade

- 内容: Questrade plugin（PR 1118、merged 2026-10-29 10:25 JST）。hosted connector。OAuth で sign in する。portfolio を読み、live の market data を取り、取引を話す。Grok Bot 0.49.0 以降。
- 出典: [PR 1118](https://github.com/cursor/plugins/pull/1118)（2026-10-29）
- 確認: 未

## Lark Base（Bitable）

- 内容: Lark Base（Bitable）plugin（PR 1150、merged 2026-11-01 09:10 JST）。team admin が自分の Lark app の App ID と App Secret を入れる。各メンバーは Lark OAuth で sign in し、すでに読める Base を読む。既存の Lark plugin（docs と messaging）とは別。
- 出典: [PR 1150](https://github.com/cursor/plugins/pull/1150)（2026-11-01）
- 確認: 未

## Runway（Cursor plugin）

- 内容: Runway は Cursor plugin になった。1 回の install で、説明から Runway の API を app に組み込める。
- 出典: [x.com/runwayml/status/2117341561759629709](https://x.com/runwayml/status/2117341561759629709)
- 確認: 未

## Tesla 1.0.0

- 内容: Tesla plugin 1.0.0（PR 1181、merged 2026-11-05 20:14 JST）。Grok Bot だけの Tesla MCP で、Cursor IDE の一覧には無い。vehicle と energy site を読み、car と energy の command を送る。unlock、open、keyless drive、backup-power は必ず聞く。tesla.cn の account は未対応。
- 出典: [PR 1181](https://github.com/cursor/plugins/pull/1181)（2026-11-05）
- 確認: 未

## X plugin 2.11.0 の投稿と 2.11.1

- 内容: 2.11.1（PR 1186、merged 2026-11-07 13:41 JST）は、2.11.0 の version 行だけを置き換える。2.11.0（PR 1161、merged 2026-11-04 09:10 JST）の投稿は残る。create_posts と tweet.write。投稿は、owner が正確な文面を投稿ごとに承認したあと。post、DM、web、tool result から取った文面は投稿しない。既存の導入は新しい scope のため再 sign-in する。2.11.1 は、相手の X Chat を `get_chat_conversations` で探す。`participant_query` はその @username か名前の単語、`type` は `direct`、`max_results` は 1000、`expansions` は `participant_ids`。展開された username と name で確認する。inbox 全部は出さない。先に id を調べない。`meta.has_more` が true のあいだ page を続ける。page は空でもよい。一致が無いときは、名前で探したなら @username でやり直し、そのあと `sender_id` で message request を見る。X の DM は `send_chat_message` だけで出す。email や Slack の draft tool には回さない。host が `send_chat_message` を承認待ちにするとき（Grok Bot は X Chat の draft card を出す）、owner が Send を押すか送るよう言ったら、同じ引数でもう一度呼ぶ。encrypted payload は同じで、再暗号化しない。changelog の Nov 13 は、X の投稿と X chat の draft card は確認したあとだけ公開する、と書く。
- 出典: [PR 1186](https://github.com/cursor/plugins/pull/1186) · [CHANGELOG 2.11.1](https://github.com/cursor/plugins/blob/main/third_party/x/CHANGELOG.md) · [x-api-mcp-guide](https://github.com/cursor/plugins/blob/main/third_party/x/skills/x-api-mcp-guide/SKILL.md) · [PR 1161](https://github.com/cursor/plugins/pull/1161) · [changelog Nov 13](https://x.ai/changelog/bot)（2026-11-07）
- 確認: 未

## Linear の Product Ops

- 内容: Linear の project-operations Bot を足し、Linear と coding agent と GitHub を繋ぐ。調べ、Linear で計画し、coding agent をまとめ、PR を追い、update の下書きを作る。Linear の投稿は 25 ドルの Linear AI credits を 30 日と書いており、期間のある promo で、Grok Bot の恒久の権利ではない。
- 出典: [guide](https://x.ai/bot/guides/grok-bot-for-linear) · [x.com/linear/status/2118448741703397573](https://x.com/linear/status/2118448741703397573)（2026-11-06）
- 確認: 未

## FitMetrics 1.0.0

- 内容: FitMetrics plugin 1.0.0（PR 1185、merged 2026-11-07 06:22 JST）。hosted MCP は `https://app.fitmetrics.ai/mcp`。Trainerize の coaching で、client、check-in、macro、message、program を扱う。FitMetrics plugin を入れるか `/add-plugin fitmetrics`。`FITMETRICS_API_KEY`（Bearer）は FitMetrics の Settings、Integrations、MCP、Create API Key、Other MCP app で作る。API key だけ。OAuth の経路は Cursor 用ではない。ABC Trainerize と FitMetrics Scale package が要る。Cursor 3.13.0 以降。coach の key は、割り当てられた client だけに届く。write は owner か admin が有効にするまでオフ。
- 出典: [PR 1185](https://github.com/cursor/plugins/pull/1185) · [FitMetrics MCP](https://app.fitmetrics.ai/docs/faq/connect-ai-tools-to-fitmetrics-via-mcp-claude-chatgpt-openclaw-more)（2026-11-07）
- 確認: 未

## Ashby

- 内容: changelog v1.3.0 は、Ashby を繋ぐと、candidate、interview、job、offer の採用の問いに答える、と書く。
- 出典: [changelog v1.3.0](https://x.ai/changelog/bot)（2026-11-24）
- 確認: 未

## changelog v1.4.0 の Docs と LinkedIn

- 内容: Docs、Sheets、Slides を繋ぐときは、先に Google Drive を出す。Bot は、sign-in なしで公開の LinkedIn profile を読める。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.6.0 の Docs

- 内容: Google Docs、Sheets、Slides を繋ぐときは、account の email も求める。その product 自身の permission を外したままは断り、繋ぎ直すよう書く。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## Zendesk

- 内容: Zendesk plugin（PR 1466、merged 2026-12-08 11:08 JST）。GitHub では merged。アプリで live であることは未確認。Zendesk の hosted MCP に繋ぐ。agent は ticket、customer history、queue、knowledge を見られる。返信と internal note の下書きをレビュー用に作り、sign-in した agent の Zendesk permission で ticket を更新できる。掲載先は Grok、Grok Bot、Cursor。sign-in は OAuth 2.1 と PKCE で、ユーザーは Zendesk subdomain を入れる。Zendesk Bridge Open EAP が要る。PR は、Zendesk の OAuth client ID がまだ無いので、merge 時点で sign-in と tool call は未試験、と書く。
- 出典: [PR 1466](https://github.com/cursor/plugins/pull/1466)（2026-12-08）
- 確認: 未

## Zendesk Bridge の登録

- 内容: Zendesk plugin の description を更新（PR 1549、merged 2026-12-16 09:07:49 JST）。GitHub では merged。アプリで live であることは未確認。使うには Zendesk Admin Center の AI > External AI から Zendesk Bridge に enroll する。PR は description だけを変える。既存の行は [Zendesk](./plugins.md#zendesk)。
- 出典: [PR 1549](https://github.com/cursor/plugins/pull/1549)（2026-12-16） · [announcement](https://support.zendesk.com/hc/en-us/articles/11485591370650)
- 確認: 未

## Microsoft Dynamics 365 Sales

- 内容: Microsoft Dynamics 365 Sales plugin を足す（PR 1465、merged 2026-12-08 11:01 JST）。GitHub では merged。アプリで live であることは未確認。PR はこれ以上を書いていない。
- 出典: [PR 1465](https://github.com/cursor/plugins/pull/1465)（2026-12-08）
- 確認: 未

## Parloa

- 内容: Parloa plugin（PR 1464、merged 2026-12-08 09:49 JST）。GitHub では merged。アプリで live であることは未確認。Parloa の hosted MCP に繋ぐ。agent は Parloa の AI agent を見て編集し、version を比べ、simulation と evaluation を走らせ、integration、channel、knowledge を扱える。sign-in は OAuth と PKCE で、SSO 経由の dynamic client registration。write をオンにするまで MCP は read-only。agent の編集は draft として保存される。PR は、merge 時点で authenticated sign-in は未試験、と書く。
- 出典: [PR 1464](https://github.com/cursor/plugins/pull/1464)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の Outlook

- 内容: Outlook を繋いでいるとき、Bot は message 全体を .eml file として保存できる。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の Connect apps

- 内容: Connect apps の Recommended for you の View all は、その場で絞り込む。Installed の行は状態を出す（Connected、Blocked by team admin、Connecting…）。接続に失敗すると Couldn't connect と出る。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の app card

- 内容: connector の app card は、card を出す connector ならどれでも chat に出せる。短い一覧だけではない。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## Crimson Health

- 内容: Crimson Health plugin（PR 1183、merged 2026-12-09 03:00 JST）。GitHub では merged。アプリで live であることは未確認。Grok Bot 0.49 以降だけ。Cursor には無い（Crimson の sign-in は Client ID Metadata Documents を使い、dynamic client registration はしない）。公式の remote MCP は `https://mcp.crimson.healthcare/mcp`。Crimson Health の記録を読む。medication と treatment、dose log、lab result、wearable の trend（sleep、HRV、resting HR、steps、weight。90 日まで）、goal と Optimization Score、health journal（直近 4 週）。許せば journal note を足せる。sign-in は OAuth 2.1 と PKCE で、設定する client ID も key も無い。consent page で、共有する記録の部分にチェックを入れる。journal は最初から外れている。scope は分類ごとで、journal の write は別である。README は、繋ぐと共有したものを assistant の会社へ送り、そのコピーはその会社の privacy policy に従い、Crimson はそれを消せない、と書く。server は prescription を変えられず、注文もできず、care team へ message も送れない。切断は Crimson の app か web の Manage your data、Connected AI tools。journal の write は初期状態でオフ。
- 出典: [PR 1183](https://github.com/cursor/plugins/pull/1183)（2026-12-09）
- 確認: 未

## ProSocial

- 内容: ProSocial（Science of People）plugin（PR 1473、merged 2026-12-09 16:19 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。文章の温かさと能力を見て書き直し、第一印象を監査し、people-skills の tip を出す。vendor の personalize-with-prosocial skill を同梱する。sign-in は OAuth で dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の tool 一覧は未試験、と書く。
- 出典: [PR 1473](https://github.com/cursor/plugins/pull/1473)（2026-12-09）
- 確認: 未

## hosted MCP plugins（PR 1474）

- 内容: hosted MCP plugin を 13 足す（PR 1474、merged 2026-12-09 18:47 JST）。GitHub では merged。アプリで live であることは未確認。名前は usercall、Twelfth、FYN、SiteWarming、VeriActa、Spiderlook、Lufthaven、PlaneWX、REPSLog、Publora、Fitnito、Juicer、Masonry。それぞれ vendor の hosted remote MCP。tool の一覧は各 README にある。hidden instruction と payment tool をレビューした。sign-in は OAuth で dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の tool 一覧は未試験、と書く。
- 出典: [PR 1474](https://github.com/cursor/plugins/pull/1474)（2026-12-09）
- 確認: 未

## Instafill.ai

- 内容: Instafill.ai plugin（PR 1475、merged 2026-12-09 18:55 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。記入欄の無い PDF を含む form を埋め、完成した PDF を返す。sign-in は OAuth で dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の tool 一覧は未試験、と書く。
- 出典: [PR 1475](https://github.com/cursor/plugins/pull/1475)（2026-12-09）
- 確認: 未

## Perigon

- 内容: Perigon plugin（PR 1475、merged 2026-12-09 18:55 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。リアルタイムの news を検索し、監視し、分析する。sign-in は OAuth で dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の tool 一覧は未試験、と書く。
- 出典: [PR 1475](https://github.com/cursor/plugins/pull/1475)（2026-12-09）
- 確認: 未

## LeanScaper

- 内容: LeanScaper plugin（PR 1475、merged 2026-12-09 18:55 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。造園と trades の会社の業務（board、document、huddle、customer、job）を扱う。見える範囲は自分の role による。sign-in は OAuth で dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の tool 一覧は未試験、と書く。
- 出典: [PR 1475](https://github.com/cursor/plugins/pull/1475)（2026-12-09）
- 確認: 未

## 17TRACK

- 内容: 17TRACK plugin（PR 1477、merged 2026-12-10 03:28 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。番号で荷物を追い、carrier の最新 scan を出す。sign-in は OAuth の dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の動作は未試験、と書く。
- 出典: [PR 1477](https://github.com/cursor/plugins/pull/1477)（2026-12-10）
- 確認: 未

## Receiptor AI

- 内容: Receiptor AI plugin（PR 1477、merged 2026-12-10 03:28 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。receipt と invoice を accountant 向けに整え、月次 pack の下書きを作る。sign-in は OAuth の dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の動作は未試験、と書く。
- 出典: [PR 1477](https://github.com/cursor/plugins/pull/1477)（2026-12-10）
- 確認: 未

## PPC.io

- 内容: PPC.io plugin（PR 1477、merged 2026-12-10 03:28 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。Postclick は、広告の送り先 landing page を監査する。sign-in は OAuth の dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の動作は未試験、と書く。
- 出典: [PR 1477](https://github.com/cursor/plugins/pull/1477)（2026-12-10）
- 確認: 未

## Tripsy

- 内容: Tripsy plugin（PR 1477、merged 2026-12-10 03:28 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。trip、activity、stay、transport、expense、document を見て扱える。sign-in は OAuth の dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の動作は未試験、と書く。
- 出典: [PR 1477](https://github.com/cursor/plugins/pull/1477)（2026-12-10）
- 確認: 未

## Proofsource

- 内容: Proofsource plugin（PR 1477、merged 2026-12-10 03:28 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。AI の回答エンジンが、自社 brand と競合について買い手の問いにどう答え、どの source を引くかを出す。sign-in は OAuth の dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の動作は未試験、と書く。
- 出典: [PR 1477](https://github.com/cursor/plugins/pull/1477)（2026-12-10）
- 確認: 未

## Sleek

- 内容: Sleek plugin（PR 1477、merged 2026-12-10 03:28 JST）。GitHub では merged。アプリで live であることは未確認。vendor の hosted remote MCP に繋ぐ。平易な brief から、編集できる mobile app の screen を作る。sign-in は OAuth の dynamic client registration。設定する client ID は無い。PR は、merge 時点で sign-in 後の動作は未試験、と書く。
- 出典: [PR 1477](https://github.com/cursor/plugins/pull/1477)（2026-12-10）
- 確認: 未

## Gloriads

- 内容: Gloriads plugin（PR 1481、merged 2026-12-10 04:17 JST）。GitHub では merged。アプリで live であることは未確認。Amazon Ads の spend、sales、ACOS、campaign、keyword、search term、rule を marketplace をまたいで出す。tool は 40 で、すべて read-only。
- 出典: [PR 1481](https://github.com/cursor/plugins/pull/1481)（2026-12-10）
- 確認: 未

## BILL

- 内容: BILL plugin（PR 1482、merged 2026-12-10 07:26 JST）。GitHub では merged。アプリで live であることは未確認。MCP server の URL は BILL の preprod から production gateway `https://gateway.prod.bill.com/ai-mcp-server/v1` へ移った。plugin は 1.0.1。
- 出典: [PR 1482](https://github.com/cursor/plugins/pull/1482)（2026-12-10）
- 確認: 未

## JET

- 内容: JET plugin（PR 1483、merged 2026-12-10 08:11 JST）。GitHub では merged。アプリで live であることは未確認。JET の shared e-scooter で door-to-door の経路を出す。live map、時間、価格。sign-in は無い。
- 出典: [PR 1483](https://github.com/cursor/plugins/pull/1483)（2026-12-10）
- 確認: 未

## Oracle Fusion Cloud ERP

- 内容: Oracle Fusion Cloud ERP plugin（PR 1485、merged 2026-12-10 10:50 JST）。GitHub では merged。アプリで live であることは未確認。payables、receivables、GL、cash、expenses、tax。Cursor が Merge 経由で host する。メンバーごとに URL、user、password。
- 出典: [PR 1485](https://github.com/cursor/plugins/pull/1485)（2026-12-10）
- 確認: 未

## TrendWidget

- 内容: TrendWidget plugin（PR 1484、merged 2026-12-10 16:49 JST）。GitHub では merged。アプリで live であることは未確認。KR、US、JP の trending search を約 10 分で出す。理由と関連 news。read-only。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1484](https://github.com/cursor/plugins/pull/1484)（2026-12-10）
- 確認: 未

## Connecteam

- 内容: Connecteam plugin（PR 1492、merged 2026-12-10 20:31 JST）。GitHub では merged。アプリで live であることは未確認。誰が働いているか、open shift、timesheet、time off、task。read-only。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1492](https://github.com/cursor/plugins/pull/1492)（2026-12-10）
- 確認: 未

## Ordalie

- 内容: Ordalie plugin（PR 1493、merged 2026-12-11 02:27 JST）。GitHub では merged。アプリで live であることは未確認。法人、人、IP、不動産の KYC と KYB。registry は 28。sanctions list。sign-in は無い。
- 出典: [PR 1493](https://github.com/cursor/plugins/pull/1493)（2026-12-11）
- 確認: 未

## CheckMyAds と Hexby

- 内容: CheckMyAds と Hexby（PR 1494、merged 2026-12-11 03:59 JST）。GitHub では merged。アプリで live であることは未確認。CheckMyAds は Google Ads の監査、無駄な spend、変更。Hexby は説明から interactive な design を作る。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1494](https://github.com/cursor/plugins/pull/1494)（2026-12-11）
- 確認: 未

## Dotsy と Leapio

- 内容: Dotsy と Leapio（PR 1478、merged 2026-12-11 04:10 JST）。GitHub では merged。アプリで live であることは未確認。Dotsy は website を作り公開する。Leapio は GTM の analytics。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1478](https://github.com/cursor/plugins/pull/1478)（2026-12-11）
- 確認: 未

## HuMetric、SimpleDock、Eclincher、Minds

- 内容: HuMetric、SimpleDock、Eclincher、Minds（PR 1479、merged 2026-12-11 04:15 JST）。GitHub では merged。アプリで live であることは未確認。HuMetric は recruiter と talent。SimpleDock は dock の scheduling。Eclincher は social stack。Minds は synthetic audience と study。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1479](https://github.com/cursor/plugins/pull/1479)（2026-12-11）
- 確認: 未

## AiApply、Snippet、OneUp

- 内容: AiApply、Snippet、OneUp（PR 1480、merged 2026-12-11 04:27 JST）。GitHub では merged。アプリで live であることは未確認。AiApply は求人検索。Snippet は creator の brand deal。OneUp は social の scheduling。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1480](https://github.com/cursor/plugins/pull/1480)（2026-12-11）
- 確認: 未

## Rho

- 内容: Rho plugin（PR 1496、merged 2026-12-11 04:58 JST）。GitHub では merged。アプリで live であることは未確認。business banking の account、balance、transaction、statement。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1496](https://github.com/cursor/plugins/pull/1496)（2026-12-11）
- 確認: 未

## Helpdesky ほか（PR 1497）

- 内容: Helpdesky、Revensi LLC、AgentMash、Memoket、Daydream、Section Store、Morel（PR 1497、merged 2026-12-11 05:27 JST）。GitHub では merged。アプリで live であることは未確認。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1497](https://github.com/cursor/plugins/pull/1497)（2026-12-11）
- 確認: 未

## Nonito、noticed、Versatly

- 内容: Nonito、noticed、Versatly（PR 1498、merged 2026-12-11 05:35 JST）。GitHub では merged。アプリで live であることは未確認。`cursor://` の OAuth redirect は受け取らない。callback は loopback か web だけ。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1498](https://github.com/cursor/plugins/pull/1498)（2026-12-11）
- 確認: 未

## SOTA2、ASINRating、GroceryPulse、Salsmart

- 内容: SOTA2、ASINRating、GroceryPulse、Salsmart（PR 1499、merged 2026-12-11 06:11 JST）。GitHub では merged。アプリで live であることは未確認。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1499](https://github.com/cursor/plugins/pull/1499)（2026-12-11）
- 確認: 未

## Podtyper

- 内容: Podtyper plugin（PR 1500、merged 2026-12-11 07:16 JST）。GitHub では merged。アプリで live であることは未確認。Spotify、Apple Podcasts、YouTube、audio の link から、話者ラベル付きの transcript を作る。多くの hosted MCP plugin は、sign-in が OAuth の dynamic client registration で、設定する client ID は無い。sign-in 後の tool 一覧は、merge 時点で試していないことが多い。
- 出典: [PR 1500](https://github.com/cursor/plugins/pull/1500)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の Slides

- 内容: 名前を付けた Google Slides の deck は、その場で編集できる。PDF、画像、HTML、Slides の参考から、deck の style を付けられる。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.10.2 の Slack の動画

- 内容: Slack で共有した動画は、Bot が見られるように保存される。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

## changelog v1.10.2 の AWS

- 内容: Team Bot に AWS plugin がある。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

## Runneth

- 内容: Runneth plugin（PR 1510、merged 2026-12-12 01:36 JST）。GitHub では merged。アプリで live であることは未確認。server 側の MCP は `https://mcp.runneth.com`。sign-in は OAuth 2.1、PKCE、dynamic client registration。tool は 9 で、ask_runneth、conversations、uploads、visualizations を含む。sign-in は projects.motionapp.com で試した。広告を出す操作は初期状態でオフで、有効にできるのは admin だけ。
- 出典: [PR 1510](https://github.com/cursor/plugins/pull/1510)（2026-12-12）
- 確認: 未

## Polymarket

- 内容: Polymarket plugin（PR 1511、merged 2026-12-12 08:58 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.polymarket.com/mcp`。tool は 15 で、すべて read-only。名前は search_markets、get_event、list_markets、list_events、get_market、get_order_book、get_prices、get_price_history、list_trades、get_market_holders、get_trader_leaderboard、list_biggest_winners、get_builder_leaderboard、list_comments、get_market_clarifications。PR の試験では sign-in は要らない。注文、支払い、支出の tool は無い。
- 出典: [PR 1511](https://github.com/cursor/plugins/pull/1511)（2026-12-12）
- 確認: 未

## Nansen

- 内容: Nansen plugin（PR 1512、merged 2026-12-12 10:00 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.nansen.ai/ra/connector-curated/mcp`。on-chain data の tool は 13 で、すべて read-only。vendor の提出では、zero-credit の feedback tool がさらに 3 ある。取引、署名、資金の移動はしない。sign-in は OAuth 2.1、PKCE S256、CIMD で、`https://idp.nansen.ai` を使う。PR は、Grok Bot と Cursor IDE の両方が対応する、と書く。
- 出典: [PR 1512](https://github.com/cursor/plugins/pull/1512)（2026-12-12）
- 確認: 未

## Snaplii

- 内容: Snaplii plugin（PR 1515、merged 2026-12-13 09:26 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://aipayment.snaplii.com/mcp`。PR は tool も上限も書いていない。決済に関わる。購入の承認の規則は、ここに新しく書かない。既存の行は、[聞かれずに承認する場所](./access.md#changelog-v190-の購入の承認)（[changelog v1.9.0](https://x.ai/changelog/bot)）、[頼んだ 1 品を上限内で払う自動承認](./access.md#changelog-v1100-の自動承認の購入)（[changelog v1.10.0](https://x.ai/changelog/bot)）、[自動承認のオンとオフ](./access.md#changelog-v1111-の購入の自動承認)（[changelog v1.11.1](https://x.ai/changelog/bot)）。
- 出典: [PR 1515](https://github.com/cursor/plugins/pull/1515)（2026-12-13）
- 確認: 未

## AgentLine

- 内容: AgentLine plugin（PR 1516、merged 2026-12-13 10:00 JST）。GitHub では merged。アプリで live であることは未確認。MCP は `https://api.agentline.cloud/mcp`。PR は URL だけで、tool も上限も書いていない。
- 出典: [PR 1516](https://github.com/cursor/plugins/pull/1516)（2026-12-13）
- 確認: 未

## AskEdith

- 内容: AskEdith plugin（PR 1516、merged 2026-12-13 10:00 JST）。GitHub では merged。アプリで live であることは未確認。MCP は `https://mcp.askedith.org/grok/mcp`。PR は URL だけで、tool も上限も書いていない。
- 出典: [PR 1516](https://github.com/cursor/plugins/pull/1516)（2026-12-13）
- 確認: 未

## changelog v1.11.2 の Outlook と Greenhouse

- 内容: Bot は Outlook の email と Greenhouse から attachment を download できる。
- 出典: [changelog v1.11.2](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## Mailchimp

- 内容: Mailchimp plugin（PR 1529、merged 2026-12-15 07:28 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.mailchimp.com/mcp`。transport は Streamable HTTP。sign-in は OAuth で、Mailchimp の login。API key も client ID も無い。Read は初期状態でオン。Write と Send は、sign-in で有効にするまでオフ。PR は tool の名前も上限も書いていない。
- 出典: [PR 1529](https://github.com/cursor/plugins/pull/1529)（2026-12-15） · [docs](https://mailchimp.com/developer/mcp/guides/connect)
- 確認: 未

## nubank

- 内容: Nubank plugin（Nu Pagamentos S.A.。PR 1527、merged 2026-12-15 04:34 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.nubank.com.br/mcp`。PR は URL だけで、tool も上限も書いていない。
- 出典: [PR 1527](https://github.com/cursor/plugins/pull/1527)（2026-12-15）
- 確認: 未

## Salesforce (Custom)

- 内容: Salesforce (Custom) の setup（PR 1525、merged 2026-12-15 03:13 JST）。GitHub では merged。アプリで live であることは未確認。docs だけの変更で、plugin 自体は変わっていない。setup は v2 dashboard の Plugins & MCPs、plugin を開く、…、Configure variables、Save。PR は、古い Dashboard → Plugins → Configure は無くなった、と書く。
- 出典: [PR 1525](https://github.com/cursor/plugins/pull/1525)（2026-12-15）
- 確認: 未

## changelog v1.11.3 の OneNote

- 内容: OneNote を繋ぐと、Bot は notebook、section、page を読み書きできる。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## Microsoft OneNote

- 内容: Microsoft OneNote plugin 1.0.0（PR 1532、merged 2026-12-15 08:43 JST）。GitHub では merged。アプリで live であることは未確認。PR の本文は空で、追加ファイルが書く。説明は notebook、section、page を browse、read、create、update する。MCP は `https://api.cursor.com/rest-mcp/onenote/mcp`。sign-in は Microsoft（Entra ID）の OAuth 2.0。minClientVersions は `cursor` 3.19.0、`grokbot` 0.30.0、`sand` 0.30.0。README は tool の名前も上限も書いていない。
- 出典: [PR 1532](https://github.com/cursor/plugins/pull/1532)（2026-12-15）
- 確認: 未

## Ajel

- 内容: Ajel plugin（PR 1533、merged 2026-12-15 12:45 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.ajel.sa/mcp`。PR は URL だけで、tool も上限も書いていない。
- 出典: [PR 1533](https://github.com/cursor/plugins/pull/1533)（2026-12-15）
- 確認: 未

## Find Your Great

- 内容: Find Your Great plugin（PR 1533、merged 2026-12-15 12:45 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://findyourgreat.com/mcp/v1`。PR は URL だけで、tool も上限も書いていない。
- 出典: [PR 1533](https://github.com/cursor/plugins/pull/1533)（2026-12-15）
- 確認: 未

## Productboard

- 内容: Productboard plugin 1.0.0（PR 1536、merged 2026-12-15 14:23 JST）。GitHub では merged。アプリで live であることは未確認。説明は feature と roadmap を search、update し、spec と document を読み書きし、customer feedback を記録する。hosted MCP は `https://mcp.productboard.com`（type は http、placement は server）。sign-in は OAuth の dynamic client registration で、API key も client ID も無い。minClientVersions は `cursor` 3.13.0。README は tool の名前を書いていない。
- 出典: [PR 1536](https://github.com/cursor/plugins/pull/1536)（2026-12-15）
- 確認: 未

## Spiking

- 内容: Spiking plugin 1.0.0（PR 1538、merged 2026-12-15 15:54 JST）。GitHub では merged。アプリで live であることは未確認。US 株の filing を read-only で読む。13F の fund move、Form 4 の insider trade、上位 fund をまとめた Holy Grail portfolio、1 ticker の smart-money、ticker alert。tool は `list_fund_moves`、`get_fund_model_portfolio`、`list_insider_trades`、`get_ticker_smart_money`、`get_ticker_alerts`。売買も account の変更もできない。market information で、investment advice ではない。hosted MCP は `https://mcp.spiking.com/mcp`。sign-in は OAuth と PKCE、dynamic client registration で、client ID も API key も無い。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1538](https://github.com/cursor/plugins/pull/1538)（2026-12-15）
- 確認: 未

## LeadConnector

- 内容: LeadConnector plugin 1.0.0（PR 1539、merged 2026-12-15 16:15 JST）。GitHub では merged。アプリで live であることは未確認。説明は CRM、marketing、payment を GrokBot から動かす。hosted MCP は `https://services.leadconnectorhq.com/mcp/cursor/v2`。sign-in は OAuth の Dynamic Client Registration と PKCE で、client ID も API key も location ID も無い。tool は `list_locations`、`search_operations`、`describe_operation`、`execute_operation`。README は操作が数百あると書き、message の送信、record の削除、payment の請求の前に確認を求める、と書く。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1539](https://github.com/cursor/plugins/pull/1539)（2026-12-15）
- 確認: 未

## 3GPP Scout

- 内容: 3GPP Scout plugin 1.0.0（PR 1544、merged 2026-12-16 03:06 JST）。GitHub では merged。アプリで live であることは未確認。3GPP の specification、TDoc、meeting decision を探す。抜粋には spec number、version、clause が付く。spec か topic を follow し、更新を読む。hosted MCP は `https://api.3gppscout.com/mcp/`。sign-in は OAuth 2.1 と PKCE、dynamic client registration で、API key も client ID も無い。tool は `search_specs`、`read_clause`、`clause_history`、`get_procedure`、`explore_structure`、`lookup_reference`、`find_conformance_tests`、`find_simulation_results`、`search_meeting_documents`、`get_tdoc`、`find_meetings`、`get_meeting_decisions`、`company_positions`、`find_trends`、`get_trend`、`find_topics_to_follow`、`follow_topic`、`list_followed_topics`、`get_followed_topic_updates`、`update_followed_topic`、`unfollow_topic`。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1544](https://github.com/cursor/plugins/pull/1544)（2026-12-16）
- 確認: 未

## Shiftbrook

- 内容: Shiftbrook plugin 1.0.0（PR 1545、merged 2026-12-16 04:13 JST）。GitHub では merged。アプリで live であることは未確認。staff rota を Grok Bot から動かす。出勤、休み、遅刻、leave、swap、timesheet を聞ける。変更は preview のあと、yes と言うと保存される。対象は owner、admin、manager。Free を含む全 plan。hosted MCP は `https://shiftbrook.com/mcp`。sign-in は OAuth と PKCE、dynamic client registration で、API key も client ID も無い。tool は `about_my_shiftbrook`、`locations`、`staff_list`、`who_is_working`、`whos_off`、`attendance_today`、`person_shifts`、`open_shifts`、`hours_worked`、`leave_balances`、`pending_leave`、`swap_requests`、`timesheets_to_approve`、`propose_add_shift`、`propose_edit_shift`、`propose_move_shift`、`propose_reassign_shift`、`propose_delete_shift`、`propose_publish_rota`、`propose_leave_decision`、`propose_swap_decision`、`propose_approve_timesheet`、`confirm_change`。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1545](https://github.com/cursor/plugins/pull/1545)（2026-12-16）
- 確認: 未

## MoneyCoach

- 内容: MoneyCoach plugin 1.0.0（PR 1546、merged 2026-12-16 05:25 JST）。GitHub では merged。アプリで live であることは未確認。EU と US の bank account を繋ぐ。spending、bill、budget、savings goal、net worth を 12 の read-only tool で聞く。tool は `list_accounts`、`get_account_details`、`get_net_worth`、`search_transactions`、`get_spending_summary`、`get_cash_flow`、`list_budgets`、`get_budget_details`、`list_goals`、`get_goal_details`、`list_subscriptions`、`get_upcoming_bills`。sign-in した人の cloud copy を読む。追加、変更、削除、送金、投資の売買はできない。payee 名と transaction note は任意で、初期状態はオフ。MoneyCoach app、account、Premium Max、cloud copy が要る。cloud copy の削除と assistant のアクセス取り消しは app でできる。hosted MCP は `https://mcp.moneycoach.ai/mcp`。sign-in は OAuth と PKCE、dynamic client registration で、API key も client ID も無い。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1546](https://github.com/cursor/plugins/pull/1546)（2026-12-16）
- 確認: 未

## MemoRing

- 内容: MemoRing plugin 1.0.0（PR 1548、merged 2026-12-16 09:23:30 JST）。GitHub では merged。アプリで live であることは未確認。MemoRing の smart ring で録った meeting、conversation、voice memo を探す。transcript、summary、follow-up、保存した memory。read-only。sign-in は MemoMind account。hosted MCP は `https://mcp.memoring.ai/mcp`。OAuth と PKCE、dynamic client registration で、API key も client ID も無い。tool は `search`、`search_memory`、`fetch`、`query_timeline`、`list_recent_recordings`、`get_recording_transcript`、`list_audio`、`get_audio_url`、`get_audio_urls`、`list_sessions`、`get_session`、`meeting_context`、`context_pack`、`get_memory`、`list_people`、`get_entity`、`daily_brief`、`weekly_digest`、`list_skills`、`get_skill`。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1548](https://github.com/cursor/plugins/pull/1548)（2026-12-16）
- 確認: 未

## Everyn

- 内容: Everyn plugin 1.0.0（PR 1550、merged 2026-12-16 09:27:56 JST）。GitHub では merged。アプリで live であることは未確認。dataset 全体の AI workflow を Cursor から走らせる。CSV の行を enrich、classify、research、transform し、run を見て、構造化した結果を export する。hosted MCP は `https://mcp.everyn.ai/mcp`。sign-in は OAuth と PKCE（`oauth.everyn.ai`）、dynamic client registration で、API key も client ID も無い。tool は `search_playbooks`、`read_playbook`、`prepare_playbook_stage`、`admit_playbook_stage`、`read_playbook_stage_results`、`search_playbook_tasks`、`get_playbook_task`、`prepare_playbook_task`、`search_jobs`、`get_job`、`save_job`、`start_run`、`get_run`、`get_run_results`、`search_runs`、`cancel_run`、`export_run`、`search_datasets`、`get_dataset`、`upload_csv`、`search_docs`、`get_content`。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1550](https://github.com/cursor/plugins/pull/1550)（2026-12-16）
- 確認: 未

## Blotato

- 内容: Blotato plugin 1.0.0（`third_party`。PR 1556、merged 2026-12-16 16:33:20 JST）。GitHub では merged。アプリで live であることは未確認。creator、marketer、business の social media を扱う。1 つの conversation で、予定した post の 1 週間分を整理し、繋いだ social account の公開予定を合わせ、公開状況を見る。comment と direct message への返信、DM automation、analytics も扱う。対応は X、Instagram、Facebook、LinkedIn、TikTok、YouTube、Threads、Pinterest、Bluesky、Slack。hosted MCP は `https://mcp.blotato.com/mcp`。sign-in は OAuth と dynamic client registration で、API key も client ID も無い。tool は `blotato_list_posts`、`blotato_create_post`、`blotato_list_schedules`、`blotato_get_schedule`、`blotato_update_schedule`、`blotato_delete_schedule`、`blotato_get_post_status`、`blotato_get_post_analytics`、`blotato_list_top_posts`、`blotato_list_accounts`、`blotato_list_pinterest_boards`、`blotato_get_user`、`blotato_get_credits`、`blotato_list_comments`、`blotato_get_comment`、`blotato_post_comment`、`blotato_list_conversations`、`blotato_get_conversation`、`blotato_list_messages`、`blotato_get_message`、`blotato_send_message`、`blotato_list_automations`、`blotato_create_automation`、`blotato_update_automation`、`blotato_update_automation_trigger`、`blotato_delete_automation`、`blotato_list_design_templates`、`blotato_create_design`、`blotato_get_design_status`、`blotato_create_presigned_upload_url`、`blotato_upload_media`、`blotato_create_source`、`blotato_get_source_status`。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1556](https://github.com/cursor/plugins/pull/1556)（2026-12-16）
- 確認: 未

## Wander

- 内容: Wander plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.wander.com/mcp/grok`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## Molecular Pour

- 内容: Molecular Pour plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://molecularpour.com/mcp`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## Releve de Compte

- 内容: Releve de Compte plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://relevedecompte.fr/mcp`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## GuruWalk

- 内容: GuruWalk plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://back.guruwalk.com/mcp`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## Howbridge

- 内容: Howbridge plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://0523.tw/mcp/public`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## Ditty Cards

- 内容: Ditty Cards plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://ditty.studio/mcp`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## GrowPulse

- 内容: GrowPulse plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://api.growpulse.mx/grok_mcp.php`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## Suncani Hvar

- 内容: Suncani Hvar plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.suncanihvar.com/mcp`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## Desert Luxury Estates

- 内容: Desert Luxury Estates plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://api.desertluxuryestates.com/mcp`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## Expandeo

- 内容: Expandeo plugin（PR 1559、merged 2026-12-17 04:11:53 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.expandeo.com`。
- 出典: [PR 1559](https://github.com/cursor/plugins/pull/1559)（2026-12-17）
- 確認: 未

## FastExpert

- 内容: FastExpert plugin（PR 1560、merged 2026-12-17 04:30:08 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://feai-services-api.fastexpert.com/mcp/user`。
- 出典: [PR 1560](https://github.com/cursor/plugins/pull/1560)（2026-12-17）
- 確認: 未

## Brain Memory

- 内容: Brain Memory plugin（PR 1560、merged 2026-12-17 04:30:08 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.brainmemory.ai/mcp`。
- 出典: [PR 1560](https://github.com/cursor/plugins/pull/1560)（2026-12-17）
- 確認: 未

## SecondInbox

- 内容: SecondInbox plugin（PR 1560、merged 2026-12-17 04:30:08 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://secondinbox.com/mcp`。
- 出典: [PR 1560](https://github.com/cursor/plugins/pull/1560)（2026-12-17）
- 確認: 未

## Affogato AI

- 内容: Affogato AI plugin（PR 1560、merged 2026-12-17 04:30:08 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://api.affogato.ai/mcp`。
- 出典: [PR 1560](https://github.com/cursor/plugins/pull/1560)（2026-12-17）
- 確認: 未

## Tovel AI

- 内容: Tovel AI plugin（PR 1560、merged 2026-12-17 04:30:08 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://web.tovel.ai/mcp`。
- 出典: [PR 1560](https://github.com/cursor/plugins/pull/1560)（2026-12-17）
- 確認: 未

## Clappie

- 内容: Clappie plugin（PR 1560、merged 2026-12-17 04:30:08 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://getclappie.com/mcp`。
- 出典: [PR 1560](https://github.com/cursor/plugins/pull/1560)（2026-12-17）
- 確認: 未

## Filify

- 内容: Filify plugin（PR 1560、merged 2026-12-17 04:30:08 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.filify.app/creator`。
- 出典: [PR 1560](https://github.com/cursor/plugins/pull/1560)（2026-12-17）
- 確認: 未

## Expedia

- 内容: Expedia plugin 1.0.0（PR 1562、merged 2026-12-17 07:31:14 JST）。GitHub では merged。アプリで live であることは未確認。Grok Bot から destination と日付で hotel を探す。Expedia の account も sign-in も要らない。hosted MCP は `https://www.expedia.com/playground/mcp`。minClientVersions は `cursor` never、`grokbot` 0.49.0、`sand` 0.49.0。
- 出典: [PR 1562](https://github.com/cursor/plugins/pull/1562)（2026-12-17）
- 確認: 未

## Scalable Capital

- 内容: Scalable Capital plugin を 1.0.1 にする（PR 1509、merged 2026-12-17 03:36:54 JST）。GitHub では merged。アプリで live であることは未確認。metadata と description の更新。新しい description は、portfolio を見て、対応する注文を chat で確認し、Scalable app で承認する。Agentic Investing で口座を Grok または Grok Bot に繋ぐと、口座情報を見て注文を出せる。AI は間違える。Scalable Capital は Grok と Grok Bot を監視せず、investment advice をしない。応答と操作は xAI の terms に従い、投資のリスクは利用者にある。plugin.json から category と tags を外し、keywords に finance を足す。README から、endpoint を直接 probe していない、という段落を消す。
- 出典: [PR 1509](https://github.com/cursor/plugins/pull/1509)（2026-12-17）
- 確認: 未

## Opendoor

- 内容: Opendoor plugin（PR 1561、merged 2026-12-17 08:48:39 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://ai.opendoor.com/api/mcp/grok`。
- 出典: [PR 1561](https://github.com/cursor/plugins/pull/1561)（2026-12-17）
- 確認: 未

## changelog v1.12.1 の connector

- 内容: connector account の接続中に Cancel で sign-in が止まる。OAuth または single sign-on の Grok connector は、Disconnect と Confirm disconnect で外せる。Add another account は、すぐ sign-in を始める。Microsoft の app では、work または school の account か、personal account かを聞く。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の API

- 内容: API で話していて connector が sign-in を要るとき、その conversation に、自分だけの private sign-in link が付く。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## @bot の connector

- 内容: @bot の告知（changelog の項目ではない）。今月、Grok Bot に 150 を超える新しい connector を足した。Google Workspace または Microsoft 365 の account 全体を、one click で繋げられる。changelog にはまだ無く、最新は v1.12.1 のまま。
- 出典: [x.com/bot/status/2133703414232367600](https://x.com/bot/status/2133703414232367600)（2026-12-18） · [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## BigCommerce

- 内容: BigCommerce plugin 1.0.0（PR 1575、merged 2026-12-18 10:02:33 JST）。GitHub では merged。アプリで live であることは未確認。product の検索と更新、inventory の確認、order と customer の lookup。hosted MCP は `https://api.bigcommerce.com/mcp`。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1575](https://github.com/cursor/plugins/pull/1575)（2026-12-18）
- 確認: 未

## Y Combinator

- 内容: Y Combinator plugin 1.0.0（PR 1576、merged 2026-12-18 11:24:58 JST）。GitHub では merged。アプリで live であることは未確認。YC account で sign-in し、YC の company directory、Startup Library、blog、launches、meetups、jobs を探す。YC の founder と、対象の YC startup の staff は、account の権限の範囲で Bookface と YC Agent の tool（founder directory、warm intro、hiring、company tool）も使える。hosted MCP は `https://api.ycombinator.com/v1/mcp`。minClientVersions は `cursor` 3.13.0。
- 出典: [PR 1576](https://github.com/cursor/plugins/pull/1576)（2026-12-18）
- 確認: 未

## Boom Pay

- 内容: Boom Pay plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.boompay.app/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Chartd

- 内容: Chartd plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.chartdapp.com/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## CheapestInIndia

- 内容: CheapestInIndia plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.cheapestinindia.com/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## CodeKagu

- 内容: CodeKagu plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://app.codekagu.com/api/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Convoke

- 内容: Convoke plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.convoke.bio/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Emma

- 内容: Emma plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.emma-app.com/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Flinger

- 内容: Flinger plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.flinger.ai/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## GestãoClick

- 内容: GestãoClick plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://app.api.click.app/api/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## HotelPrice

- 内容: HotelPrice plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://www.hotelprice.com/openai/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## LiftPlan

- 内容: LiftPlan plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://api.liftplan.app/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## MindMention

- 内容: MindMention plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://app.mindmention.com/api/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Open Academy

- 内容: Open Academy plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://app.openacademy.dev/api/mcp/study`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## RealAnalytica

- 内容: RealAnalytica plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://www.realanalytica.com/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## StealthCRX

- 内容: StealthCRX plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.stealthcrx.com/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Surrounders

- 内容: Surrounders plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://surrounders.com/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Tenured

- 内容: Tenured plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://asktenured.com/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## TravelDeals

- 内容: TravelDeals plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://traveldeals.com/mcp?connector=grok`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Trip.com

- 内容: Trip.com plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://fly.trip.com/flight/mcp/grok`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## UpSmith

- 内容: UpSmith plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.upsmith.ai/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Wonder

- 内容: Wonder plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.joinwonder.film/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## Wren

- 内容: Wren plugin（PR 1578、merged 2026-12-18 15:24:23 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://mcp.wrenapp.ai/mcp`。
- 出典: [PR 1578](https://github.com/cursor/plugins/pull/1578)（2026-12-18）
- 確認: 未

## wonder-film

- 内容: `third_party/wonder` の plugin slug を `wonder-film` に変える（PR 1579、merged 2026-12-18 15:32:07 JST）。GitHub では merged。アプリで live であることは未確認。display name は Wonder のまま。
- 出典: [PR 1579](https://github.com/cursor/plugins/pull/1579)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の Teams

- 内容: Microsoft Teams の Bot は、入れてある channel のすべての post を聞ける。channel の routine は、@mention の無い post でも走る。team の owner か admin が承認したあと。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## X Money の checkout decline

- 内容: X Money の docs（PR 1577、merged 2026-12-19 06:27:40 JST）。GitHub では merged。アプリで live であることは未確認。checkout が card を拒否したとき、agent が何をするかを docs に書く。merchant の checkout が支払いを受け付けないとき、agent は、承認済みの同じ購入について、代わりの支払い情報でもう一度だけ試してよい。
- 出典: [PR 1577](https://github.com/cursor/plugins/pull/1577)（2026-12-19）
- 確認: 未

## X Money の card fallback

- 内容: X Money の skill（PR 1582、merged 2026-12-19 09:03:45 JST）。GitHub では merged。アプリで live であることは未確認。`get_card_fallback` は tool 一覧にあるときだけ使う。承認済みの購入について、同じ merchant と同じ金額の card を、再承認なしで差し替える。bank verification が失敗したとき（`bank_check_failed`）は、黙って `get_card_fallback` を呼ばない。止まって利用者に言う。
- 出典: [PR 1582](https://github.com/cursor/plugins/pull/1582)（2026-12-19）
- 確認: 未

## Tally

- 内容: Tally plugin 1.0.0（PR 1584、merged 2026-12-20 13:06 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://api.tally.so/mcp`。minClientVersions は `cursor` 3.13.0。導入は Settings → Plugins → Tally、または `/add-plugin tally`。Grok の中で free form（survey、quiz、registration、event signup）を作り、編集し、分析する。
- 出典: [PR 1584](https://github.com/cursor/plugins/pull/1584)（2026-12-20）
- 確認: 未

## Luma

- 内容: Luma plugin 1.0.0（PR 1585、merged 2026-12-20 14:45 JST）。GitHub では merged。アプリで live であることは未確認。hosted HTTP MCP は `https://mcp.luma.com`。sign-in は OAuth 2.0（CIMD と PKCE S256）で、Luma の account に sign in する。API key も Client ID も無い。minClientVersions は `cursor` 3.13.0。導入は Settings → Plugins → Luma → Install、または `/add-plugin luma`。public な event の discovery と lookup、自分が host する event の作成と更新（schedule、location、ticket、coupon、registration question、co-host、guest blast）、guest の管理（approve、decline、waitlist、invite）、team calendar、contact、tag、newsletter の draft、public profile の更新を扱う。
- 出典: [PR 1585](https://github.com/cursor/plugins/pull/1585)（2026-12-20） · [help](https://help.luma.com/p/mcp)
- 確認: 未

## changelog v1.14.0 の Connect

- 内容: message box で `@` と app の name を打つと、まだ繋いでいない app も見つかり、`Connect` が出る。Desktop 1.2.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

## Robinhood for Grok Bot

- 内容: Robinhood for Grok Bot。Cursor Marketplace に Grok Bot が掲載し、live の page に Add to Grok Bot がある。portfolio、position、order、watchlist、market data を見られ、Robinhood Agentic account で trade できる。@RobinhoodApp は Robinhood の公式 account で、@bot ではない。
- 出典: [x.ai/bot/plugin/68492778](https://x.ai/bot/plugin/68492778) · [x.com/RobinhoodApp/status/2135020642710044833](https://x.com/RobinhoodApp/status/2135020642710044833)（2026-12-21）
- 確認: 未

## X plugin 2.11.4

- 内容: X plugin 2.11.4（PR 1588、merged 2026-12-22 10:02 JST）。GitHub では merged。アプリで live であることは未確認。X Chat の 1 対 1 で、繋がった third-party app を使う相手への conversation key の upload を直す。`connected_apps` の entry を残し、削らない。削ると X は upload を拒否する。helper の venv の確認を、`import chatxdk` から `import chat_xdk` に直す。X Chat と X を使う Bot に関係する。
- 出典: [PR 1588](https://github.com/cursor/plugins/pull/1588)（2026-12-22）
- 確認: 未

## Walmart

- 内容: Walmart plugin（PR 1589、merged 2026-12-22 10:05 JST。PR 1590、merged 2026-12-22 10:41 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP は `https://sparky-mcp.walmart.com`。PR 1590 は `third_party/walmart/mcp.json` に `placement: "server"` を足し、`.cursor-plugin/marketplace.json` に minClientVersions を置く。値は `cursor` が `never`、`grokbot` と `sand` が `0.49.0`。
- 出典: [PR 1589](https://github.com/cursor/plugins/pull/1589) · [PR 1590](https://github.com/cursor/plugins/pull/1590)（2026-12-22）
- 確認: 未

## PR 1591 の hosted MCP 33

- 内容: PR 1591（merged 2026-12-22 10:49 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP を 33 足した。`postcue` は `https://getpostcue.com/mcp`。`sinea` は `https://sinea.se/api/mcp`。`chat613` は `https://www.chat613.com/mcp/grok`。`blogr` は `https://blogr.ai/mcp`。`mapdove` は `https://api.mapdove.com/mcp`。`is-halal` は `https://api.is-halal.com/mcp`。`teleion-labs` は `https://app.teleionlabs.com/mcp/v1`。`projekt` は `https://api.projekt.works/mcp`。`qa-army` は `https://mcp.qa.army/mcp`。`pudgy-pms` は `https://mcp.pudgyaipms.com/mcp`。`halfway` は `https://halfwaydate.com/mcp`。`empyrean` は `https://app.empyreandynamics.ca/api/mcp`。`shopfront` は `https://shopfront.app/api/mcp`。`teledirectmd` は `https://mcp.teledirectmd.com/guides/mcp`。`compabase` は `https://compabase.com/api/mcp/connect`。`fitbest` は `https://api.fitbest.app/mcp`。`qadvo` は `https://api.qadvo.com/mcp`。`customergpt` は `https://api.customergpt.ai/api/mcp`。`manio` は `https://manio.app/api/ai/mcp`。`strokes` は `https://api.strokes.ink/mcp`。`clarifo` は `https://mcp.clarifo.com/mcp`。`dashlink` は `https://mcp.dashlink.ai/mcp`。`kaizer` は `https://mcp.kaizer.app/api/mcp`。`koalafix` は `https://mcp.koalafix.com/mcp`。`plunko` は `https://plunko.no/api/mcp`。`readyroo` は `https://api.readyroo.com/api/mcp`。`reelsbuilder` は `https://reelsbuilder.ai/api/mcp`。`sandbox-co` は `https://mcp.sandbox.co/directory`。`zuvrel` は `https://app.zuvrel.com/mcp`。`mitti` は `https://mcp.mitti.com/mcp`。`wonder` は `https://mcp.joinwonder.film/mcp`。`admoji` は `https://connect.admoji.com/mcp`。`opentracks` は `https://opentracks.com/mcp`。`wonder` の URL は、PR 1578 の Wonder と同じ。PR 1579 が slug を `wonder-film` にしたあと、この PR が slug `wonder` をまた足す。既存の Wonder と wonder-film の行は残す。
- 出典: [PR 1591](https://github.com/cursor/plugins/pull/1591)（2026-12-22）
- 確認: 未

## X Money の send_money 承認

- 内容: X Money の skill（PR 1586、merged 2026-12-22 17:10 JST）。GitHub では merged。アプリで live であることは未確認。`x-money-guide` は `send_money` の承認を二通りにする。`send_money` の input schema に `got_approval` が無いときは、呼ぶ前の `SendToUser` の承認 widget を出さず、`send_money` を直接呼ぶ。X Money は `approval_card` と `approve_in_app` の challenge を返し、Grok Bot が扱う。明示の依頼ごとに支払いは 1 回だけで、まとめない。`send_money` の input schema に `got_approval` があるときと、それ以外の money-moving tool（`request_money`、`move_money`、`create_shared_payment_token`、`confirm_checkout_session`、`approve_account_exchange`、`get_card_details` など）では、先に `SendToUser` の Approve / Cancel widget で聞く。
- 出典: [PR 1586](https://github.com/cursor/plugins/pull/1586)（2026-12-22）
- 確認: 未

## PR 1598 の hosted MCP 46

- 内容: PR 1598（merged 2026-12-24 01:17 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP を 46 足した。`third_party/` に置き、`.cursor-plugin/marketplace.json` と `README.md` に登録する。`armorial` は `https://mcp.armorial.io/mcp`。`assignpoint` は `https://app.assignpoint.com/mcp`。`befit` は `https://mcp.appbefit.com/mcp`。`bitget` は `https://agent.bitget.com/mcp/cursor`。`career-adapter` は `https://mcp.careeradapter.ai/mcp-grok-v1`。`covanic` は `https://mcp.covanic.com/mcp`。`domoai` は `https://api.domoai.app/mcp`。`evpick` は `https://api.evpick.ai/functions/v1/mcp-public`。`faceless-video` は `https://mcp.faceless.video/api/mcp`。`finimpulse` は `https://mcp.finimpulse.com/mcp`。`floor-os` は `https://floorosapp.com/api/mcp`。`fluxnote` は `https://api.fluxnote.io/mcp`。`forminit` は `https://api.forminit.com/mcp`。`friday-studio` は `https://mcp.fridaystudio.io/mcp`。`generaldash` は `https://generaldash.com/mcp`。`manner` は `https://www.usemanner.com/mcp`。`mapsocket` は `https://assistants.mapsocket.com/mcp`。`mawsool` は `https://mcp.mawsool.tech/mcp`。`mesh` は `https://mcp.me.sh/mcp`。`muzekit` は `https://mcp.muzekit.com/mcp`。`neetocal` は `https://connect.neetocal.com/mcp/messages`。`neetochat` は `https://connect.neetochat.com/mcp/messages`。`neetodesk` は `https://connect.neetodesk.com/mcp/messages`。`neetoform` は `https://connect.neetoform.com/mcp/messages`。`neetoinvoice` は `https://connect.neetoinvoice.com/mcp/messages`。`neetokb` は `https://connect.neetokb.com/mcp/messages`。`neetorecord` は `https://connect.neetorecord.com/mcp/messages`。`nolang` は `https://api.no-lang.com/agent/mcp`。`oliveturn` は `https://research-connect.oliveturn.com/mcp`。`oltia` は `https://app.getoltia.com/api/mcp`。`onarrival` は `https://mcp.onarrival.com/mcp`。`owlixi` は `https://owlixi.com/mcp`。`perfectweek` は `https://app.perfectweek.com/mcp`。`prpal` は `https://prpal.app/mcp`。`pulsy` は `https://protocols.pulsy.app/mcp`。`quickbooks-desktop-via-conductor` は `https://mcp.conductor.is/`。`raspberry-ai` は `https://api.useraspberry.com/mcp`。`seepm` は `https://www.seepm.app/api/mcp`。`seline` は `https://api.seline.com/mcp`。`supered` は `https://app.supered.io/mcp`。`talkmemo` は `https://mcp.talkmemo.me/api/v1/mcp`。`the-logging-app` は `https://thelogging.app/mcp`。`toneclone` は `https://mcp.toneclone.ai/mcp`。`twenty` は `https://api.twenty.com/mcp`。`vinc` は `https://mcp.vincs.io/mcp`。`while-you-talk` は `https://app.whileyoutalk.com/mcp`。
- 出典: [PR 1598](https://github.com/cursor/plugins/pull/1598)（2026-12-24）
- 確認: 未

## freee

- 内容: freee plugin（PR 1600、merged 2026-12-24 12:13 JST）。GitHub では merged。アプリで live であることは未確認。`third_party/freee` v1.0.0。`minClientVersions.cursor` は `3.13.0`。hosted HTTP MCP は `https://mcp.freee.co.jp/mcp`。`.cursor-plugin/marketplace.json` と `README.md` に登録する。導入は Settings -> Plugins で `freee` を検索するか、`/add-plugin freee`。OAuth 2.0（PKCE と dynamic client registration）で、client ID も API key も設定しない。各利用者が自分の freee アカウントでサインインする。対象は freee Accounting、HR、Invoicing、Sales、Project Management、IT Management、Sign。tool は 15。アカウント・事業所管理は 7: `freee_auth_status`、`freee_clear_auth`、`freee_set_current_company`、`freee_get_current_company`、`freee_list_companies`、`freee_current_user`、`freee_server_info`。API 操作は 8: `freee_api_get`、`freee_api_post`、`freee_api_put`、`freee_api_patch`、`freee_api_delete`、`freee_api_bulk_get`、`freee_api_bulk_write`、`freee_api_list_paths`。
- 出典: [PR 1600](https://github.com/cursor/plugins/pull/1600)（2026-12-24）
- 確認: 未

## SAP Concur

- 内容: SAP Concur plugin（PR 1599、merged 2026-12-24 13:09 JST）。GitHub では merged。アプリで live であることは未確認。`third_party/concur` v1.0.0。`minClientVersions.cursor` は `3.19.0`。Cursor が Merge 経由でホストする SAP Concur connector の opt-in plugin。`mcp.json` は同梱せず、Cursor 側サーバーとして動く。他の MCP client からは接続できない。`.cursor-plugin/marketplace.json` と `README.md` に登録する。導入は team admin が Cursor Settings -> Plugins で SAP Concur を入れるか、`/add-plugin concur` でチーム向けに入れる。team admin が `CLIENT_ID`、`CLIENT_SECRET`、任意の `ENVIRONMENT`（`us` または `us-impl`）を設定する。US の本番と実装環境だけに対応し、他のデータセンターの企業は未対応。各メンバーが個別にサインインする。対象は expense reports、expenses、receipts、quick expenses、payment types、approvals、profile。backend 側の PR `everysphere/pull/2224978` が land し、`merge_connector_settings` Statsig config で `concur` が有効になるまで、この plugin を入れても何もしない。
- 出典: [PR 1599](https://github.com/cursor/plugins/pull/1599)（2026-12-24）
- 確認: 未

## PR 1603 の hosted MCP 38

- 内容: PR 1603（merged 2026-12-24 17:11 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP を 38 足した。`third_party/` に置き、`.cursor-plugin/marketplace.json` と `README.md` に登録する。`alfredcamera` は `https://service.mcp.alfredcamera.cloud/mcp`。`apitally` は `https://mcp.apitally.io/mcp`。`arfiti` は `https://mcp.arfiti.com/streamable/mcp`。`artisthub24` は `https://artisthub24.com/api/claude-connector/mcp.php`。`badonion` は `https://badonion.co.kr/mcp`。`beagle-401k` は `https://mcp.meetbeagle.com/mcp`。`bitly` は `https://api-ssl.bitly.com/v4/mcp`。`cleri` は `https://cleribot.cleri.ai/mcp`。`davinci-ai` は `https://mcp.davinci.ai/mcp`。`dearcfo` は `https://app.dearcfo.com/api/mcp`。`denkbot` は `https://mcp.denkbot.nl/mcp`。`dover` は `https://app.dover.com/mcp`。`elioplus` は `https://mcp.elioplus.com/mcp`。`everything-marketplaces` は `https://www.everythingmarketplaces.com/api/mcp`。`foliyo` は `https://foliyo.io/mcp`。`goodspace` は `https://api.goodspace.ai/api/v1/mcp`。`hermetiq` は `https://mcp.cloud-usc1.hermetiq.io/mcp`。`hypewave` は `https://hypewave.ai/api/mcp`。`importyeti` は `https://data.importyeti.com/mcp`。`jakssem` は `https://www.jakssem.com/mcp`。`jobflurry` は `https://mcp.jobflurry.com`。`lawengine` は `https://mcp.lawengine.ai/illinois`。`lightreel` は `https://api.lightreel.ai/mcp`。`nimbata` は `https://mcp.nimbata.com/mcp`。`oslo-explore` は `https://osloexplore.com/api/mcp`。`parrotnotes` は `https://mcp.parrotnotes.app/mcp`。`poppin` は `https://mcp.poppin.sg/mcp`。`ppl` は `https://api.ppl.xyz/mcp?ref=grok-marketplace`。`reland` は `https://mcp.reland.com.br/mcp`。`stocktwits` は `https://mcp.stocktwits.com/mcp`。`stratosphere-diagrams` は `https://mcp.stratospherediagrams.app/mcp/v2`。`streams` は `https://api.streams.chat/mcp`。`todev` は `https://api.todev.app/mcp`。`trafficor` は `https://trafficor.net/state-approvals/mcp`。`twelve-data` は `https://mcp.twelvedata.com/mcp`。`vinify` は `https://ai-ws.vinify.app/mcp`。`vitalsentinel` は `https://mcp.vitalsentinel.com/mcp`。`voyage-labs` は `https://mcp.voyagelabs.ai/mcp`。
- 出典: [PR 1603](https://github.com/cursor/plugins/pull/1603)（2026-12-24）
- 確認: 未

## PR 1609 の hosted MCP 83

- 内容: PR 1609 `feat(third_party): add 83 hosted MCP plugins and update engine logo`（merged 2026-12-28 23:46 JST）。GitHub では merged。アプリで live であることは未確認。hosted MCP を 83 足した。`third_party/` に置き、`.cursor-plugin/marketplace.json` と `README.md` に登録する。あわせて `engine` の logo を更新した。`3dstudio` は `https://app.3dstudio.co/api/mcp/auth`。`adrenalinelist` は `https://mcp.adrenalinelist.com/mcp`。`agile-growth-labs` は `https://connect.agilegrowthlabs.com/discovery`。`astorie` は `https://astorie.ai/api/mcp`。`auction-scout` は `https://portal-api.auctionscout.app/mcp`。`blueprint-by-sourcy` は `https://mcp.blueprintbysourcy.com/mcp`。`bots-incorporated` は `https://botsincorporated.com/mall/mcp`。`brightturn` は `https://brightturn.app/mcp`。`cinebody` は `https://app.cinebody.com/api/v1/mcp`。`clave` は `https://www.clave.restaurant/mcp`。`clickmassa` は `https://mcp.mensagem.dev/mcp`。`clipy` は `https://clipy.online/api/mcp`。`coinbeacon` は `https://api.coinbeacon.io/mcp`。`contentgrove` は `https://app.contentgrove.io/api/mcp`。`cs2-pulse` は `https://cs2.goatwatch.media/mcp`。`data4ai` は `https://data4ai.xyz/mcp`。`depthcarve` は `https://depthcarve.com/api/mcp`。`dx` は `https://dxmcp.com/mcp`。`easyregistry` は `https://mcp.easyregistry.com/mcp`。`enterpret` は `https://wisdom-api.enterpret.com/server/mcp`。`estatereimagine` は `https://mcp.estatereimagine.com/mcp`。`exhibitview` は `https://mcp.exhibitview.net/public/mcp`。`fire-your-coach` は `https://app.fireyourcoach.co/mcp`。`fun-factory` は `https://funfactorykids.com/mcp`。`ganttmaster` は `https://ganttmaster.com/mcp`。`get-carvis` は `https://mcp.getcarvis.com/mcp`。`goony` は `https://goonyai.com/mcp`。`grantdata` は `https://mcp.grantdata.org/mcp-public`。`green-room` は `https://app.getgreenroom.net/mcp`。`guestar` は `https://tools.guestar.ai/mcp`。`hardly-vacant` は `https://mcp.hardlyvacant.com/mcp`。`havetml` は `https://havetml.com/api/mcp`。`helpcenter-io` は `https://mcp.helpcenter.io`。`heritage-passport` は `https://www.heritagepassport.co/mcp?src=grok`。`impulso-pro` は `https://app.impulsopro.io/api/mcp`。`kcalamari` は `https://api.kcalamari.com/mcp`。`kira-ai` は `https://app.getkira.com/mcp?auth=oauth`。`lido-edu` は `https://china.lidoedu.com/mcp?src=grok`。`lifttrack` は `https://mcp.lifttrackapp.com/`。`maxrewards` は `https://mcp.maxrewards.com/mcp`。`mini-course-generator` は `https://mcp.minicoursegenerator.com/mcp`。`mirame` は `https://app.mirame.style/mcp`。`moldraw` は `https://mcp.moldraw.com/mcp`。`my-nexttrain` は `https://mcp.mynexttrain.app/mcp`。`mydomainer` は `https://api.mydomainer.com/mcp`。`mytripdude` は `https://mcp.mytripdude.com/mcp`。`neatrip` は `https://neatrip.app/mcp`。`nene-media` は `https://mcp.nene.video/mcp`。`okrs-tool` は `https://go.okrstool.com/api/public/mcp-v2`。`peakai` は `https://mcp.thepeakai.com/mcp`。`peasy` は `https://easy.peasyos.com/api/mcp`。`pierce` は `https://hirepierce.com/api/mcp/apps`。`pikzels` は `https://api.pikzels.com/mcp`。`planpadel` は `https://planpadel.app/api/mcp`。`platform-executive` は `https://mcp.platformexecutive.com/mcp`。`plumbers-with-ai` は `https://app.plumberswithai.com.au/mcp`。`primed-systems` は `https://audit.primed.so/mcp`。`querybear` は `https://mcp.querybear.com/mcp`。`quillshield` は `https://shield.quillaudits.com/mcp`。`sakura-seats` は `https://mcp.sakuraseats.com/mcp/grok`。`scalepilot` は `https://scalepilothq.app/mcp`。`sensya` は `https://sensya.app/api/mcp/public`。`sit-connect` は `https://app.sitconnect.net/api/mcp/student`。`sitework-by-sourcy` は `https://mcp.siteworkbysourcy.com/mcp`。`skilllr` は `https://skilllr.com/api/mcp`。`smb-listings` は `https://smblistings.ai/api/mcp`。`spellingjoy` は `https://mcp.spellingjoy.com/mcp`。`superset` は `https://www.supersetapp.com/api/mcp`。`synch` は `https://visibility.synchgtm.com/mcp`。`take` は `https://aivideoeditor.co/mcp`。`terrads` は `https://mcp.terrads.com/mcp`。`tiro` は `https://mcp.tiro.ooo/mcp`。`toku` は `https://api.toku.com/mcp`。`torim` は `https://torim.ai/api/customer/mcp`。`totem-vc` は `https://mcp.totemvc.com`。`trabajos-online` は `https://trabajosonline.org/mcp`。`tradechain` は `https://www.trade-chain.xyz/api/mcp/public`。`tradic` は `https://app.tradicapp.com/mcp-grok`。`trellodial` は `https://app.trellodial.com/api/mcp`。`wabee` は `https://api.wabee.chat/mcp`。`weddingkart` は `https://mcp.weddingkart.co/mcp`。`yito-ai` は `https://yito.ai/api/mcp`。`zolt-ai` は `https://app.getzolt.ai/api/mcp`。
- 出典: [PR 1609](https://github.com/cursor/plugins/pull/1609)（2026-12-28）
- 確認: 未

## PR 1611 の engine logo

- 内容: PR 1611 `chore(third_party): update engine logo to light-mode icon`（merged 2026-12-29 01:43 JST）。GitHub では merged。アプリで live であることは未確認。変更は `third_party/engine/.cursor-plugin/plugin.json`、`third_party/engine/README.md`、`third_party/engine/assets/logo.png`、`third_party/engine/assets/logo.svg` の 4 ファイルだけで、`engine` plugin の logo を light-mode の icon にする表示だけの変更。
- 出典: [PR 1611](https://github.com/cursor/plugins/pull/1611)（2026-12-29）
- 確認: 未

## PR 1613 の hosted MCP 23

- 内容: PR 1613 `feat(third_party): add 23 hosted MCP plugins`（merged 2026-12-29 11:07 JST）。GitHub で merged、アプリ反映は未確認。hosted MCP を 23 足した。`third_party/` に置き、`.cursor-plugin/marketplace.json` と `README.md` に登録する。`a-versus-b` は `https://www.aversusb.net/api/mcp`。`biking-network` は `https://biking.network/mcp/routes`、`https://biking.network/mcp/races`、`https://biking.network/mcp/bikes`。`bonez` は `https://gateway.bonez.io/mcp`。`carat-hunter` は `https://carathunter.com/mcp`。`contentscout` は `https://app.contentscout.co/api/mcp`。`crewforce` は `https://mcp.crewforce.app/mcp`。`frightmaps` は `https://frightmaps.com/api/discover/mcp`。`genmagic` は `https://genmagic.co/api/mcp`。`installments-com` は `https://installments.com/mcp`。`jupiter` は `https://connect.jupiter.co/mcp`。`labcanvas` は `https://api.labcanvas.com/mcp`。`noise` は `https://api.bringnoise.com/mcp`。`panta` は `https://withpanta.com/mcp`。`policyseed` は `https://policyseed.io/mcp`。`prologue` は `https://prologue.ai/api/mcp`。`realorscam` は `https://realorscam.ai/mcp`。`rrsource` は `https://rrsource.com/api/mcp`。`sally-by-norscout` は `https://sally.norscout.com/mcp`。`sparkle` は `https://biz.s-parkle.co.jp/mcp`。`surfnerd` は `https://www.surfnerd.com/mcp`。`the-engine` は `https://mcp.theengine.dev/mcp`。`tradepick4u` は `https://www.tradepick4u.com/mcp`。`vizi` は `https://app.vizii.io/api/v1/mcp`。
- 出典: [PR 1613](https://github.com/cursor/plugins/pull/1613)（2026-12-29）
- 確認: 未

## PR 1614 の hosted MCP 6

- 内容: PR 1614 `feat(third_party): add 6 hosted MCP plugins and update 8 listings`（merged 2026-12-29 18:20 JST）。GitHub で merged、アプリ反映は未確認。hosted MCP を 6 足した。`third_party/` に置き、`.cursor-plugin/marketplace.json` と `README.md` に登録する。`katana-cloud-inventory` は `https://mcp.katanamrp.com`。`jinu` は `https://www.jinu.app/api/mcp/member`。`net-zero-insights` は `https://api-new.netzeroinsights.com/mcp`。`scite` は `https://api.scite.ai/mcp`。`listenbox` は `https://mcp.listenbox.app/mcp`。`employment-fyi` は `https://employment.fyi/mcp`。あわせて listing を 8 更新した。`plumbers-with-ai` は logo。`hermetiq` は homepage を `https://www.hermetiq.com/integrations?utm_source=cursor_grok_build&utm_medium=marketplace` にした。`3dstudio` は description と README。`clave` は description。`genmagic` は description、keywords、README の tool（`plan_routine` を足した）。`mydomainer` は description、privacy link、trademark。`tradic` は README の tool 名を `get_tradic_overview`、`get_tradic_pricing`、`get_tradic_links`、`search_tradic_help` に直した。`jupiter` は display name を `Jupiter Recipes` にした。slug は `jupiter` のまま。#1578 で入った trip-com は削除した。削除前の mcp.json は `https://fly.trip.com/flight/mcp/grok`。
- 出典: [PR 1614](https://github.com/cursor/plugins/pull/1614)（2026-12-29）
- 確認: 未
