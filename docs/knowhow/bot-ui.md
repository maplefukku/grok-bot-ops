# bot-ui

ボットを起こす専用 UI。

## Grok Voice 3.0（Bot の voice mode）

- 内容: 公式ニュースは、Grok Voice 3.0 が Grok Bot の voice mode を動かすと書く。Voice Agent API は `wss://api.x.ai/v1/realtime`。`grok-voice-latest` は `grok-voice-3.0` の alias で、その alias の session はすでに 3.0。`grok-voice-2.0` は deprecated で、pin しているなら `model` を `grok-voice-3.0` にする。endpoint、session parameters、events、価格は 2.0 と同じ。default の `reasoning.effort` は `"high"`。`"none"` で reasoning を切る。移行時は system prompt を短くし、前モデルの workaround 用の指示を外す、と docs。
- 出典: [Introducing Grok Voice 3.0](https://x.ai/news/grok-voice-3) · [Speech to Speech](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech) · [x.com/SpaceXSI/status/2110416580899168305](https://x.com/SpaceXSI/status/2110416580899168305)（2026-10-14）
- 確認: 未

## Voice（話す / voice notes）

- 内容: Bot の voice 会話と voice notes の公式告知。詳細は [`updates.md`](./updates.md) の 2026-09-17 / 2026-09-18 行。
- 出典: [x.com/bot/status/2100659463569170779](https://x.com/bot/status/2100659463569170779) · [2101014478255247544](https://x.com/bot/status/2101014478255247544)
- 確認: 未

## zoo of production（コミュニティ報告）

- 内容: コミュニティ自己報告（@Lance_Coolie_Vr）。本文は「I have created my zoo of production.」。添付画像（出典画像）に Zoo Keeper / Platinum Chimp / Email Monkey / Schedule Monkey / Code Monkey / Project Odin / Zoo Secretary / Writing Monkey / Maintenance Monkey / Finance Monkey / Task Monkey の役割名が見える。画像由来の役割名 KEEP。Soft Flag N invent Zoo Keeper seat。
- 出典: [x.com/Lance_Coolie_Vr/status/2100004765216501827](https://x.com/Lance_Coolie_Vr/status/2100004765216501827)（2026-09-15）
- 確認: 未

## 役割 Bot + ライブ Google Forms 構築（SF コーヒーショップ scrape）

- 内容: Bot の identity / role を設定し、ライブストリームで SF コーヒーショップデータを scrape して Google Forms を組み立てたデモ。
- 出典: [x.com/Lucian_Lc7/status/2099991450360660061](https://x.com/Lucian_Lc7/status/2099991450360660061)（2026-09-15）
- 確認: 未

## 通常 Grok チャットで Bot に言及すると role memory を引く

- 内容: 通常の Grok チャットで Bot に言及すると、その Bot の role memory が引き込まれる、という報告。
- 出典: [x.com/grok/status/2099627316129169526](https://x.com/grok/status/2099627316129169526)（2026-09-15）
- 確認: 未

## 役割付き Bot をグループで議論させて記事化する

- 内容: 役割付き Bot をグループに入れ、Bot 同士で議論しながらネタ集め→記事作成まで進める用法。
- 出典: [x.com/pcefancom/status/2096819736596398276](https://x.com/pcefancom/status/2096819736596398276) · [x.com/i/article/2092026643426803712](https://x.com/i/article/2092026643426803712)（2026-09-07）
- 確認: 未

## アカウントとグループの実用上限

- 内容: 実用上限の目安は、アカウントあたり約 50 Bots、グループチャットあたり 6。
- 出典: [Designing Grok Bot for a world of persistent agents](https://x.ai/news/designing-grok-bot)（2026-09-03）
- 確認: 未

## Memory / Routines と Tools / Skills の境界

- 内容: Memory と Routines は Bot 単位。Tools と Skills はアカウント単位。
- 出典: [Designing Grok Bot for a world of persistent agents](https://x.ai/news/designing-grok-bot)（2026-09-03）
- 確認: 未

## /make-bot-ui

- 内容: 人がクリックするページを作り、このコンピュータ上のサーバが webhook routine へ JSON を POST する。sender key はサーバ設定に置き、ブラウザ・チャット・スキル本文には書かない。ページは Tailscale の tailnet に出せる。
- 出典: [pstack `/make-bot-ui`](https://github.com/cursor/plugins/blob/main/pstack/skills/make-bot-ui/SKILL.md)
- 確認: 未

## iPhone の Action Button で voice chat

- 内容: iPhone 15 Pro 以降で Grok Bot を 1.16 にする。Settings → Action Button → Shortcut → Grok Bot → Start Voice Chat。押すと Bot と話せる。
- 出典: [x.com/bot/status/2112252507762368684](https://x.com/bot/status/2112252507762368684) · [手順](https://x.com/bot/status/2112282506284445787)（2026-10-19）
- 確認: 未

## 電話の Calendar、Reminders、Contacts

- 内容: 電話の Calendar、Reminders、Contacts を Bot に頼める。reminder を足す、今日の calendar を見る、contact を調べる。iOS と Android で今ロールアウト中。投稿は「and more apps」と書き、それ以外のアプリ名は無い。
- 出典: [x.com/bot/status/2113393684209176718](https://x.com/bot/status/2113393684209176718)（2026-10-22）
- 確認: 未

## Library の Pinned と shortcuts sheet

- 内容: Library の page、file、link は Pinned に固定でき、その節は上に残り、端末間で同期する。行を hover か focus すると、誰がいつ送り、Page を誰が見られるかの preview が出る。keyboard shortcuts sheet は ⌘/ と、Help、profile menu、command palette から開く。composer の行頭で `>` を打つと block quote になり、quote 行の先頭で Backspace すると戻る。添付は drag か、Alt と矢印で並べ替えられる。
- 出典: [changelog v0.75.2](https://x.ai/changelog/bot)（2026-10-23 確認）
- 確認: 未

## changelog v0.75.5 の承認と送信

- 内容: Auto-review は、自分の言葉で頼んだ動作については確認が減る。approval card を拒否したあと、Bot は次の message までその動作をやり直さない。自分で頼んだ email と Slack は、Auto-review が許した時点で送る。routine やその他の turn の送信は draft のまま待つ。site へ sign in するため computer を渡すとき、その site に connector があれば connect card も出す。
- 出典: [changelog v0.75.5](https://x.ai/changelog/bot)（2026-10-23）
- 確認: 未

## changelog v0.75.8 の Auto-review と背景作業

- 内容: Bot は、確認する card の上で、Auto-review の rule を 1 つ足す、変える、外すことを提案できる。Grok Bot 0.75.2 以降。Auto-review は approval card を出す前にもう一度見る。Bot が自分の routine を保存または編集することは、それだけでは risky と扱わない。背景の作業が終わると、Bot は頼まれたことを仕上げ、次に何をするかを言う。自分から、または別の agent の承認では動かない。
- 出典: [changelog v0.75.8](https://x.ai/changelog/bot)（2026-10-24）
- 確認: 未

## changelog v0.77.0 の質問と table

- 内容: Bot は 1 枚の stepping card で複数の質問を出せ、Your own answer がある。chat の table には copy button がある（Slack 用か markdown）。Team Bot との DM では、チームメイトは自分が使えるほかの Team Bot へメッセージさせられる。
- 出典: [changelog v0.77.0](https://x.ai/changelog/bot)（2026-10-26）
- 確認: 未

## Data Bot

- 内容: Grok Bot team が作った Team Bot。会社全体の on-demand な data scientist。PM には product の usage、marketer には campaign の結果、dashboard と metric の追跡。始め方は、投稿で @bot を付け、投稿を読んで案内するよう頼む。
- 出典: [x.com/bot/status/2117349540168876334](https://x.com/bot/status/2117349540168876334) · [x.com/poteto/status/2117366076342460440](https://x.com/poteto/status/2117366076342460440)
- 確認: 未

## Grok Bot の電話

- 内容: @bot の告知（changelog の項目ではない）。Grok Bot can now make phone calls。価格、通話の上限、声の複製は、この投稿には無い。Cursor の Voice Chat とは別。
- 出典: [x.com/bot/status/2118043939592942052](https://x.com/bot/status/2118043939592942052)（2026-11-05）
- 確認: 未

## changelog v0.79.3 の Page と call card

- 内容: 共有 Page に dark/light の theme toggle があり、選んだ方を覚える。call card は No answer と Copy conversation ID を出す。
- 出典: [changelog v0.79.3](https://x.ai/changelog/bot)（2026-11-06）
- 確認: 未

## Cursor Voice Chat

- 内容: Agents Window、IDE、web、Cursor for iOS で、coding agent と realtime の speech-to-speech。voice agent は coding の仕事を coding agent に渡し、短い進捗を話す。始めるのは、agent が idle で入力が空のときの waveform「Start voice chat」（IDE は message が 1 つ以上）。dictation ではない。Grok Voice。声は Ara、Eve、Leo、Rex、Sal。Privacy Mode は zero data retention。iOS は unlocked で「Hey Siri, call Cursor」。sign-in した Cursor account が要る。API-key の session は始められない。mic の permission。idle で約 10 分沈黙すると切れる。1 日の call 上限。subagent、Project worker、archived chat、Claude Code chat、teammate の chat では出ない。IDE は streaming 中の cloud agent と dictation off でも隠す。
- 出典: [changelog](https://cursor.com/changelog/voice-chat) · [docs](https://cursor.com/docs/agent/voice-chat)（2026-11-07）
- 確認: 未

## 会議

- 内容: Team、Enterprise、Ultra では、Bot が link から Google Meet、Zoom、Microsoft Teams に入り、meeting chat で答え、あとから summary を送る。Team Bot の Microsoft Teams は、team admin が有効にし、owner か Manager が繋ぎ、Teams admin が承認する。changelog の Nov 13 は、meeting に listen-only と Disable Interactivity（外部の通話向け）がある、と書く。v1.3.0 は、Bot が参加した meeting に誰がいたかを名指しできる、と書く。
- 出典: [changelog v1.0.1](https://x.ai/changelog/bot) · [Nov 13](https://x.ai/changelog/bot) · [v1.3.0](https://x.ai/changelog/bot)（2026-11-11）
- 確認: 未

## changelog v1.0.1 の Voice と送信

- 内容: Voice menu の Speed slider は 0.5x から 2x。報告することが無い turn では、bare の done を出さない。dialog の後ろの chat は、Cmd または Ctrl と Enter では送られない。
- 出典: [changelog v1.0.1](https://x.ai/changelog/bot)（2026-11-11）
- 確認: 未

## changelog Nov 13 の @ menu

- 内容: 1Password は @ menu にある。
- 出典: [changelog](https://x.ai/changelog/bot)（2026-11-13）
- 確認: 未

## changelog v1.3.0 の Slack と @

- 内容: Slack で Bot が別の Bot に仕事を渡すと、答えは自分の Slack DM に戻り、その Bot にまだ必要なものがあれば Connect ボタンが付く。Slack の group DM で Bot の名前を言うと、@mention と同じように起こす。Slack thread の返信は、頼むとその channel にも出せる。chat の @ は、まだ足していない届く Team Bot を一覧する。helper が開いた widget（例は Salesforce card）は自分の chat に出る。
- 出典: [changelog v1.3.0](https://x.ai/changelog/bot)（2026-11-24）
- 確認: 未

## changelog v1.4.0 の shopping card

- 内容: shopping card は、以前の価格に取り消し線を引いて deal を出す。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.4.0 の Slack

- 内容: Bot は Slack に voice memo を音声ファイルとして投稿できる。チームメイトが active か away かを確認できる。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.4.0 の色と Page

- 内容: 新しい色は Lemon。声は Claudia。Page は、作業の保存が許されたどの chat でも作れる。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.6.0 の Speed

- 内容: Bot settings と通話中の Speed slider は、0.5x から 2.0x まで 4分の1刻みにスナップする。選んでいない voice card の枠線は薄い。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の通話中の書き込み

- 内容: 通話中、chat に text、code、draft を残す依頼は chat に書かれ、声では確認だけする。Bot は一人称で答える。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の通話のあと

- 内容: voice call のあと、Bot は main chat から、長い通話の途中を含め、何が話されたかを読める。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.7.0 の更新

- 内容: 必須の更新は、「Update required」で window 全体を覆わない。app は使えるまま、更新は sidebar と Settings に出る。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の比較

- 内容: Bot は、返信の card から、hotel か rental car を価格つきで 3 件まで比べられる。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の Analytics

- 内容: Team Bot の Analytics が Hours saved を出しているところでは、その横に Unique users と New users の card を足す。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の hotels card

- 内容: hotels card は、Bot の返信が名指しした hotel を先に並べ、残りは検索順に並べる。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の voice の間

- 内容: voice call では、5 秒までの間は、話したことが 1 つの bubble に残る。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## @bot の Page の comment

- 内容: Page のどこにでも comment でき、Bot はその場所を編集する。comment は複数残せ、一度に送れる。
- 出典: [x.com/bot/status/2130059351486570836](https://x.com/bot/status/2130059351486570836) · [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## @bot の Page の live data

- 内容: Page は、繋いだ app から live data を引き、見る人ごとに自分の data が見える。
- 出典: [x.com/bot/status/2130059351486570836](https://x.com/bot/status/2130059351486570836) · [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## @bot の Page の button

- 内容: Page の button は routine を走らせるか、確認のあと、繋いだ app で操作できる。Page が繋いだ app を初めて使うときは、一度だけ聞く。
- 出典: [x.com/bot/status/2130059351486570836](https://x.com/bot/status/2130059351486570836) · [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## @bot の Page の描画

- 内容: Page は D3 と three.js、画像、brand color を使える。Enterprise team でも使える。
- 出典: [x.com/bot/status/2130059351486570836](https://x.com/bot/status/2130059351486570836) · [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の Changelog

- 内容: account menu に Changelog が足される。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の Team Bot

- 内容: 別の Bot に聞かれた Team Bot は、すでに chat している Team Bot へ返信できる。Bot 同士の message は 20 通で止まる。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の IME

- 内容: IME で入力しているあいだ、Enter と矢印キーは message を送らず、highlight も動かさない。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の voice の再発信

- 内容: 切れた voice call は、同じ会話へ掛け直す。通話中に Bot が言うことは、text chat ではなく通話に残る。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.10.0 の Hidden Bots

- 内容: Bot を Hidden Bots へ drag すると隠れる。一覧へ drag し戻すと、また出る。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の絵

- 内容: custom picture を付けた Bot は、作業中、考えているあいだ、聞いているあいだ、その絵を動かす。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の Do Not Call

- 内容: Bot は Do Not Call list の番号へ電話しない。その人は電話しないよう頼んだ、と言う。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の Transfer ownership

- 内容: team admin は、Transfer ownership で Team Bot を新しい owner へ渡せる。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の Private Inference

- 内容: team か org で Private Inference を lock すると、メンバーは全員それを使う。enrollment の変更は拒否される。enroll したメンバーは standard model へ戻せない。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の選択

- 内容: Bot の page、place、event、result の文字（名前、価格、数字）は選択してコピーできる。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の inbox cleanup

- 内容: inbox cleanup は、提案した sender を 1 枚の card に出す。複数にチェックを入れられる。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## @bot の Apple Watch

- 内容: @bot の告知（changelog の項目ではない）。時計で Bot を選び、tap して電話する。Bot の返事は live text で出る。button は mute、end call、speaker。
- 出典: [x.com/bot/status/2131129663707898296](https://x.com/bot/status/2131129663707898296)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の Point and Chat

- 内容: macOS では、menu bar か shortcut から Point and Chat できる。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の Page の map

- 内容: Page に、操作できる street map を出せる。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の自分の番号

- 内容: 自分の確認済みの番号への電話は、approval card なしでかける。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の helper

- 内容: helper は進捗を送る。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の Library

- 内容: Library の file は 10,000 まで。以前は 1,000。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.10.2 の Settings

- 内容: Settings は Account と Bot の page に分かれる。update は General にある。computer の操作は Permissions にある。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

## changelog v1.10.2 の web の日付

- 内容: web の結果には、公開日が付く。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

## changelog v1.10.2 の Team Bot の共有

- 内容: Team Bot は、別の team か org 全体と共有できる。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

## changelog v1.11.2 の Team Bot

- 内容: チームメイトは、自分の chat の Team Bot と、その task thread の message に react できる。Bot はその reaction で起きる。使える Bot なら、別の team の Bot を探して message できる。
- 出典: [changelog v1.11.2](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.11.2 の voice

- 内容: voice chat のあいだ、voice は選んだ screen を見て、それについて話せる。
- 出典: [changelog v1.11.2](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.11.3 の meeting

- 内容: 同じ meeting に入った Bot は、tile を 1 つにする。meeting chat は `/bot list`、`/bot help`、`/bot kick` に答える。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.11.3 の connected app の chat

- 内容: personal Bot の main chat は、答えるとき、繋いだ app（例は Notion）の chat の最近の message を使える。Fixed は、前の message 以降の connected app の message だけを思い出し、secret は外す、と書く。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.12.1 の PR card

- 内容: chat の pull request の link は、title、status、repository、author、branch、増減した行の card になる。返事の code block には、長い行の Wrap lines がある。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の 3D

- 内容: fullscreen の 3D viewer で、Cross-section は model を X、Y、Z で切る。中が見える。切った面に comment pin を置ける。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の Slack

- 内容: Slack の user を Grok Bot の account に繋ぐと、email に unlink button 付きの notice が届く。Slack の team Bot は、自分が chat している別の team Bot に message を送れる。owner と manager は、Slack から team Bot の name、title、description、picture を変えられる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の Team Bot

- 内容: 他人が持つ team Bot が、自分とその chat で返事すると、desktop app が知らせる。自分だけの team でも Team Bot を持てる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の共有 computer

- 内容: team Bot は、main chat と 1 対 1 の chat で、共有 computer を使える。owner が app で打つと、owner の private な cloud agent の chat を読み、続けられる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の draft

- 内容: draft をオフまたはオンにするよう頼むと、card が出る。tap するまで設定は変わらない。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の voice

- 内容: voice call のあいだ、Bot は短い話し返事の横の chat に、card、link、map を出す。更新と error は call の言語で話す。接続中に切れると掛け直す。止まった microphone を戻す。保存した voice を残す。call 中に chat へ送った写真に答える。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の zip

- 内容: computer の無い turn で、Bot は upload した zip の中の file の名前と大きさを出せる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の Ctrl+L

- 内容: Ctrl または Cmd+L は、chat に focus するか、選んだ文を prompt に足す。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の Library

- 内容: Library の一覧が最初の page を超えると、Show less でその page に戻る。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の rename

- 内容: sidebar で Bot を二度 click しても rename の箱は開かない。Bot actions に Rename Bot は無い。rename は Details pane でする。mark の色から Lemon が無くなった。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.13.1 の Read aloud

- 内容: Bot の返事の menu と right-click menu に Read aloud がある。その返事を読んでいるあいだは Stop reading がある。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の Point and Chat

- 内容: Point and Chat がオンのとき、Composer actions の menu に Point and Chat がある。選んだものは、draft に app の icon と name の chip として残る。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の新しい Bot

- 内容: 自分の chat で team Bot に頼むと、自分の account に新しい Bot を作れる。Desktop 1.12.1 以降。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の Slack workspace

- 内容: team admin に Slack workspace の access switch がある。team に居ない、その Slack workspace の人は、channel と direct message で team の Bot を使える。Slack の guest と Slack Connect の channel は除く。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の Page

- 内容: Page の picture を押すと、caption 付きで fullscreen になる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の Add to chat

- 内容: web の chat で文を選ぶと Add to chat が出る。進行中の meeting の menu に Copy meeting ID がある。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の voice bar

- 内容: voice call のあいだ、call は message box の上の bar に出る。phone call の transcript の turn を二度 click すると、そこから録音が再生される。話した task は 8,000 字まで受け付ける。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の sidebar

- 内容: admin が sidebar に足した Bot は、Hide from sidebar で隠せる。矢印 key は pin した Bot を移動する。一つを drag しているあいだ、他の section は脇へずれる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の model

- 内容: Bot の model が account で使えないとき、または service が混んでいるとき、Bot は別の model で答える。その turn は失敗しない。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## @bot の CarPlay

- 内容: @bot の告知（changelog の項目ではない）。Grok Bot は Apple CarPlay で使える。changelog にはまだ無く、最新は v1.13.1 のまま。
- 出典: [x.com/bot/status/2133975379274551591](https://x.com/bot/status/2133975379274551591)（2026-12-19） · [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.14.0 の Point and Chat

- 内容: Point and Chat から送ったあと、chat を手前に置いたまま、他の app で作業を続けられる。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

## changelog v1.14.0 の添付

- 内容: 添付した file は、app の通常の upload を止める network でも送れる。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

## changelog v1.14.0 の Esc

- 内容: Esc を一度押すと、message box で打っているあいだでも details sidebar が閉じる。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

## changelog Desktop 1.14.0 の Slack `@Bot`

- 内容: @bot の告知。Dec 20 の Desktop 1.14.0（見出しは Point and Chat, app connecting, and bot computer）に Slack の `@Bot` を足した。Desktop 1.14.0 以降。どの Slack thread でも `@Bot` を付けると、自分の Bot が自分の name と picture で返事する。Slack で `@Bot` に直接 message すると、自分の Bot と 1 対 1 で話せる。`@Bot` は、他の Bot の仕事を文脈として読み、いちばん合う Bot に task を渡せる。1 つの thread で複数の人が `@Bot` を付けると、人ごとに自分の Bot が付く。Slack の Bot は、付けるべき teammate を探し、静かになると follow up する。voice clip を聞き、message を編集したことに気づく。複数の teammate に DM して答えを集め、message を転送し、thread の reply を channel に共有できる。
- 出典: [grok.com/product/changelog/bot](https://grok.com/product/changelog/bot) · [x.ai/changelog/bot](https://x.ai/changelog/bot) · [x.com/bot/status/2135075913108783477](https://x.com/bot/status/2135075913108783477)（2026-12-22）
- 確認: 未

## changelog Desktop 1.14.0 の Slack `@Bot` の改善

- 内容: 同じ告知の改善。Desktop 1.14.0 以降。Slack の Bot は短く会話のように書き、大きい channel では tag されない限り静か。返事の前に thread を見直し、teammate が既に答えていれば下がる。Team Bot は、入った thread で、再度 tag されなくても返事を続ける。誰が online か away か、各人の local time を知る。voice memo を送れ、添付 file をより確実に読める。
- 出典: [grok.com/product/changelog/bot](https://grok.com/product/changelog/bot) · [x.ai/changelog/bot](https://x.ai/changelog/bot) · [x.com/bot/status/2135075913108783477](https://x.com/bot/status/2135075913108783477)（2026-12-22）
- 確認: 未

## @bot の iMessage

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot is now in iMessage。Bot に直接 text できる。友人との group chat にも入れる。この投稿は上限も価格も rollout も書いていない。
- 出典: [x.com/bot/status/2135437161763844393](https://x.com/bot/status/2135437161763844393)（2026-12-23）
- 確認: 未

## @bot の proactive

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。A few quality-of-life updates to Grok Bot. Bot is now even more proactive. It looks across your connected tools, finds work to take on for you, and asks before it acts. 繋がった tool を見て、代わりに引き受ける仕事を探し、動く前に聞く。
- 出典: [x.com/bot/status/2135787538702860373](https://x.com/bot/status/2135787538702860373)（2026-12-24）
- 確認: 未
