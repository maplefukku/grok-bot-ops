# routines

Grok Bot の routine（定期実行・イベント・webhook）の公式の使い方。

## email の plus aliases だけで routine を走らせる

- 内容: @bot は、plus aliases に対応したので、あるアドレス宛のメールだけで routine を走らせられる、と書いている。引用された @SamSokolin は、dedicated aliases で送受信でき、特定 alias 宛のメールだけで発火する routine を組める、と書いている。どちらの投稿も alias の字面は書いていない。help は plus alias に触れておらず、You can have one address、Routines can't filter by subject、と書く。送信は毎回、全文の draft を出して Send を押すまで出ない。routine も含む。新着メールだけでは chat も Bot の起床も起きず、作った routine 経由でだけ動く。routine は差出人のアドレスかドメインでは絞れ、subject では絞れない。
- 出典: [x.com/bot/status/2111184278377857410](https://x.com/bot/status/2111184278377857410)（2026-10-16） · [x.com/SamSokolin/status/2110496237241667621](https://x.com/SamSokolin/status/2110496237241667621)（2026-10-14） · [Give your Bot an email address](https://cursor.com/help/grok-bot/agent-email)
- 確認: 未

## away-mode: Slack 監視とスマホ承認

- 内容: Slack 監視と unblock、難しいゲートはスマホ承認、レビュー基準を skill/Cloud Agent に載せて人間は必要時だけ。
- 出典: [x.com/ChrisSimpson/status/2099958339954241688](https://x.com/ChrisSimpson/status/2099958339954241688)（2026-09-15）
- 確認: 未

## すべてを routine にしない

- 内容: 判断が重い仕事やゴールが動く仕事は manual assign のままにし、すべての job を routine にしない。
- 出典: [x.com/Michael_Fenech_/status/2100190209937715408](https://x.com/Michael_Fenech_/status/2100190209937715408)（2026-09-16）
- 確認: 未

## 毎日の AI newsletter を Slack に出荷

- 内容: Grok Bot が毎日の AI newsletter を作成し、社内 Slack チャネルへ配信する運用例。
- 出典: [x.com/Mensmulti/status/2100005119366750673](https://x.com/Mensmulti/status/2100005119366750673)（2026-09-15）
- 確認: 未

## 一度録画して教える（各 Bot に cloud VM）

- 内容: 各 Grok Bot は専用 cloud VM を持つ。自分が一度やる様子を録画して job を教える、という用法。
- 出典: [x.com/ChrisSimpson/status/2099988464162812369](https://x.com/ChrisSimpson/status/2099988464162812369)（2026-09-15）
- 確認: 未

## ChatGPT → Grok Bot の bridge（Bridge Bot + webhook routine + skill）

- 内容: Grok Bot に "Bridge Bot" を新設し、webhook trigger の routine を作り、ChatGPT 側にその webhook へコマンドを送る skill を作る。ChatGPT から Grok Bot へ routine の設定、状態確認、作業の委譲を送れる、という報告。
- 出典: [x.com/moritzkremb/status/2097621535955833166](https://x.com/moritzkremb/status/2097621535955833166)（2026-09-09）
- 確認: 未

## webhook + iOS ショートカットでスマホの入力を Bot へ

- 内容: Grok Bot の webhook で外部からの入力を受けてワークフローに繋ぎ、iOS ショートカットと組み合わせてスマホから Grok Bot へ入力しやすくする、という用法。
- 出典: [x.com/0xlangeai/status/2097505793079931247](https://x.com/0xlangeai/status/2097505793079931247)（2026-09-09）
- 確認: 未

## 例外監視 webhook → GitHub issue と fixer

- 内容: 例外監視サービスから webhook を受け、GitHub issue を作りつつ Bot の webhook に投げて fixer を起こす運用例。incoming webhook が使える前提。
- 出典: [x.com/claytonlz/status/2097381463847297443](https://x.com/claytonlz/status/2097381463847297443) · [raises.dev](https://raises.dev/)（2026-09-08）
- 確認: 未

## Teach a task（デモから skill）

- 内容: Teach a task が使えるとき、ブラウザ作業を最大10分デモ録画して skill 下書きを作れる。マイク音声は録らない。秘密はデモ中に出さず secure handoff を使う。できた skill は draft。見えない場合は文章指示から skill を作らせる。
- 出典: [Skills and routines](https://docs.x.ai/grok-bot/skills-routines-and-automations)（2026-09-07 確認）
- 確認: 未

## 監視 webhook → Cloud Agent で PR

- 内容: Laravel Nightwatch（web + telemetry）と Sentry（iOS + Android）から webhook を受け、Laravel Cloud のヘルスは API の定期チェック。エラーが出たら Cloud Agent を起こして PR を作る運用例。
- 出典: [x.com/teslascope/status/2094570345902845980](https://x.com/teslascope/status/2094570345902845980)（2026-08-31）
- 確認: 未

## 担当ボットに付ける

- 内容: routine は「その定期作業を持つ Bot」に作る。スケジュールとタイムゾーン、入力、期待結果、承認境界、ソース欠損時の振る舞いを確認する。1 Bot は最大 50 routine。直近 20 回の実行記録が残る。バックグラウンド routine はノート PC を閉じても動く。
- 出典: [Skills and routines](https://docs.x.ai/grok-bot/skills-routines-and-automations)（2026-08-29 確認）
- 確認: 未

## イベント起点は狭くする

- 内容: Cursor アカウント連携で、Slack メッセージや GitHub 通知などから routine を起こせる。プラグインの Slack / GitHub とは別接続のことがある。「すべての新着」のような広いリスナーはノイズになり、usage を食う。
- 出典: [Skills and routines](https://docs.x.ai/grok-bot/skills-routines-and-automations)（2026-08-29 確認）
- 確認: 未

## webhook routine

- 内容: pstack の `/make-bot-ui` は `trigger: { "type": "webhook" }` の routine を作り、外部 UI のサーバから JSON を POST してボットを起こす手順を書く。sender key はサーバに置き、ブラウザやチャットに出さない。
- 出典: [pstack `/make-bot-ui`](https://github.com/cursor/plugins/blob/main/pstack/skills/make-bot-ui/SKILL.md)
- 確認: 未

## 運用の型（このリポジトリの採用ルール）

- 内容: routine 1 本につき専用ボット 1 体。原稿は [`routines/`](../../routines/README.md) を正本にし、貼り付け先を実体とする。出力には毎回処理件数を含めさせ、コスト異常に気づけるようにする。
- 出典: 上項（担当ボットに付ける）を、この司令室の規約にしたもの。[Skills and routines](https://docs.x.ai/grok-bot/skills-routines-and-automations)
- 確認: 済（このリポジトリの規約）

## changelog v0.71.2 の tag 付きアドレスと routine

- 内容: changelog v0.71.2 は、タグ付きアドレス（例 name+shop@）から送れ、その tag の routine はそのメールだけに走る、と書く。上の 2026-10-16 の投稿は alias の字面を書いていない。routine がサイトへの sign-in を要するときは、静かに止まらず、その段でチャットに聞く。Disable drafts を選んだ Bot は、自分のアドレスからの email を draft card なしですぐ送る。
- 出典: [changelog v0.71.2](https://x.ai/changelog/bot)（2026-10-21 確認）
- 確認: 未

## IncidentWatch / IncidentSweep を routine に転用するときの型

- 内容: 記事の型は 2 つの Bot。IncidentWatch は 5 分ごとに直前 15 分を見る。人が incident かを決め、確認後に公開の status page へ出す。IncidentSweep は、考える対象、除外、送る文面を聞き、自信が無い一致は外し、承認前に batch と含めるチケットと文面を見せる。小さな batch で送り、承認後にチケットを足さず、失敗したら止まって報告する。
- 出典: [Give Bots jobs, not tasks](https://x.ai/news/incident-sweep)（2026-10-21 確認）
- 確認: 未

## 繰り返しの report は更新される page にする

- 内容: 繰り返し出す report、memo、dashboard は page にする。Bot に page を頼み、一緒に直し、最新に保たせる。@ericzakariasson が役に立つと書いた例は launch burn-down lists、@bot と直す design docs、morning briefs、今週やったこと。
- 出典: [x.com/bot/status/2112992872857252082](https://x.com/bot/status/2112992872857252082) · [x.com/ericzakariasson/status/2112995956090454238](https://x.com/ericzakariasson/status/2112995956090454238)（2026-10-21）
- 確認: 未

## changelog v0.75.2 の routine

- 内容: routine は Bot の inbox を読める。Team Bot の owner と manager は、Configure から collaborator に routine の作成を許せる。routine が sign out した connector に当たると、その connector の Reconnect card が chat に出て、1 日に最大 1 回である。webhook routine の menu は URL と key を示し、key は reveal するまで隠れる。
- 出典: [changelog v0.75.2](https://x.ai/changelog/bot)（2026-10-23 確認）
- 確認: 未

## changelog v0.75.5 の routine 上限

- 内容: routine は合計で 1 時間に 300 回まで走る（以前は 100）。1 routine あたり 200 回まで。Team Bot の routine が Slack thread に返信すると、Bot はその thread を追い、あとからの返信には @mention なしで答える。
- 出典: [changelog v0.75.5](https://x.ai/changelog/bot)（2026-10-23）
- 確認: 未

## changelog v0.75.8 の routine 編集

- 内容: Auto-review は approval card を出す前にもう一度見る。Bot が自分の routine を保存または編集することは、それだけでは risky と扱わない。
- 出典: [changelog v0.75.8](https://x.ai/changelog/bot)（2026-10-24）
- 確認: 未

## 販売の準備と follow-up

- 内容: SpaceXSI の sales では、rep が準備と follow-up を routine にする。
- 出典: [news](https://x.ai/news/grok-bot-sales)（2026-10-27）
- 確認: 未

## changelog v0.78.1 の time zone

- 内容: 新しい Bot の最初の chat で作った routine は、ユーザーの time zone で走る。
- 出典: [changelog v0.78.1](https://x.ai/changelog/bot)（2026-10-27）
- 確認: 未

## changelog v0.79.0 の one-off

- 内容: one-off の routine は走ったあとオフになる。
- 出典: [changelog v0.79.0](https://x.ai/changelog/bot)（2026-11-05）
- 確認: 未

## changelog v1.2.3 の routine

- 内容: routine が connector の sign-in を失うと、reconnect まで scheduled run は飛ばす。reconnect card は notification と、Slack または Teams の DM にも届く（0.79.2 以降）。routine は自分の chat の前の会話を読める。
- 出典: [changelog v1.2.3](https://x.ai/changelog/bot)（2026-11-18）
- 確認: 未

## changelog v1.4.0 の event

- 内容: routine は、次の定期確認を待たず、event が来たときにすぐ始められる。対象は Slack、GitHub、Origin、Microsoft Teams、Linear、Sentry、PagerDuty、Gmail、Bot 自身の email inbox、webhook。filter は、特定の条件のときだけ始める。event 起点の routine は、定期確認では credit を使わない。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.4.0 の購入

- 内容: routine は買える。許可した routine は、設定した上限の中で checkout を終えるか、支払うための order card を残す。各 routine の行に「Let this routine buy」がある。card は、どの保存した card で払うかを示し、切り替えられる。期限の切れた許可は「Renew purchase permission」を出す。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.4.0 の一覧

- 内容: Bot は、ほかの Bot にあるものも含め、すべての routine を一覧できる。manager は、chat からメンバーの personal routine を取得、一時停止、削除できる。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.6.0 の Gmail

- 内容: routine の Gmail trigger がメールを読めないとき、Bot は Gmail を繋ぐよう聞くか、メールを確認する watch か schedule へ routine を移す。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の watch

- 内容: 繋いだ app か page の watch を保存するとき、Bot は何を見るかを言い、どのくらいの頻度で確認するかは言わない。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の止まった page

- 内容: page が止まったままの routine は、notice を出して一時停止する。ほかの source は変化の報告を続ける。cooldown 中に着いた変化は、cooldown が終わってから一度報告する。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の personal Bot

- 内容: personal Bot に保存した routine は、保存した team の下で、繋いだ app を確認する。setup が終わっていないもの、または 1 日何も読まないものは、一時停止してそのことを言う。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の team 共有

- 内容: team と共有された personal Bot の routine はオフになり、Bot は owner 自身の chat でそのことを言う。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の一覧

- 内容: routine の一覧を頼まれると、Bot は memory から答えず、一覧する。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.7.0 の dialog

- 内容: routine の dialog の見出しは、その routine の名前である。その下に Active か Paused を出す。footer は Delete、次に Pause か Resume、次に Edit である。Delete と Pause/Resume は、使ってよいときだけ出る。Edit は、自分が owner の personal Bot に出る。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の Instructions

- 内容: routine の dialog では、Instructions card は短い window の中に収まり、長い文はその中でスクロールする。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の Buy then

- 内容: routine の purchase card の承認ボタンは「Buy then」と出る。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の login

- 内容: 共有していない自分の Bot の routine は、保存した login を、その login が保存されている site で記入できる。保存してある内容は変えない。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の自己削除

- 内容: routine は、自分の実行中に自分を削除できる。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の next run

- 内容: 再開した routine の next run は、まだ先の時刻を示し、すでに過ぎた時刻は示さない。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.9.0 の Instructions

- 内容: routine の Instructions はその場で開く（Show more と Show less）。routine の filter と instructions は、Slack の人と channel を名前で出す。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の retry

- 内容: 繋いだ app を聞く routine は、app が rate-limit か error のとき、壊れたとして止めず、待ってやり直す。繋いだ app を見る routine は、1 回の確認で読む件数を超えた項目も拾う。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の Slack の二重配信

- 内容: routine を始める Slack message は、Slack が 2 回届けても run は 1 回である。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.10.0 の run

- 内容: 失敗した routine の run は、run history で failed になる。走ったままにはしない。run は、helper の結果を待ってから報告する。Slack へ出せないときは、何も送っていないと言う。restaurant の予約は、確認を見てから完了と報告する。meeting の報告は、しなかったこととその理由を言う。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.11.1 の connector

- 内容: routine を保存するとき、必要な connector が繋がっているかを確かめる。Mac と電話アプリの run は、止まって理由を言う。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.10.2 の Gmail

- 内容: 新しく作った Gmail の routine は、始まる前の mail を扱わない。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

## changelog v1.10.2 の exact minute

- 内容: 1 回だけの、分まで指定した routine は、数秒以内に走る。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

## changelog v1.11.3 の block

- 内容: website が routine を止めたあと、後の run は次を試すまで長く待つ。そのあと止まり、routine を再開できると言う。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.11.3 の Outlook

- 内容: 繋いだ Outlook に新しい mail が着くと、routine を始められる。message が着くとすぐ走る。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## @bot の code mode

- 内容: @bot の告知（changelog の項目ではない）。code mode で routine を繰り返し使える script にする。routine は 2 倍速くなり、複雑な仕事では token を 30% 少なく使う。changelog にはまだ無く、最新は v1.11.3 のまま。
- 出典: [x.com/bot/status/2132945446033133958](https://x.com/bot/status/2132945446033133958)（2026-12-16） · [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.13.1 の rule と mail

- 内容: computer で調べている Bot は、ペースを守り、早くまとめる。開いている chat は、足した rule と外した rule にすぐ従う。email の draft は、繋いだ mailbox から確認して送れる。reply も含む。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の 15 分

- 内容: Grok を使う routine が 15 分以内にまた走ると、前回の run から続ける。行きと帰りで違う cabin を頼むと、両方の cabin を持つ 1 枚の ticket があればそれを出す。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## @bot の web page の watch

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot can also watch any web page for changes. Price drops, restocks, open appointments, and more. 任意の web page の変化を見られる。値下げ、再入荷、空いた予約など。
- 出典: [x.com/bot/status/2135787543794975006](https://x.com/bot/status/2135787543794975006)（2026-12-24）
- 確認: 未
