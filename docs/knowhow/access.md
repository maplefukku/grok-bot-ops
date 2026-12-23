# access

加入プランと、使えるアプリ。

## The X Subscription

- 内容: 発表ページの月額は Free $0、Plus $8/month、Premium $30/month（4x Plus。以前は SuperGrok と Cursor Pro と X Premium+ を合わせて $90/month）、Super $100/month（15x Plus）、Ultra $200/month（50x Plus）。pricing は allowance が weekly に更新され、Grok の中では Chat、Imagine、Voice、Bot が同じ pool。Grok API はその pool から引かない、と models-and-pricing の FAQ。@cursor_ai は、有料プランが Cursor、Grok Build、他の Grok 製品で 1 つの usage pool を共有し、同等の Cursor プランと比べ Grok モデルの coding usage が twice で、Premium、Super、Ultra に Grok Bot が含まれると書いている。pricing の Premium 行にも Grok Bot がある。third-party models は Premium 以上で API list price。使った分だけ払い、spending caps を置ける。@cursor_ai は、新プランでは Grok の usage を増やすため、Cursor の third-party models が API pricing に移る、と書いている。Team は Premium、Super、Ultra を individual と同じ per-seat 価格で、古い Cursor Teams より per seat が安く coding usage は 3x。SSO、admin controls、consolidated billing、usage analytics、SOC 2。Enterprise は 1 dashboard と、Grok と Cursor をまたぐ 1 usage pool。既存の SuperGrok、Cursor、X Premium は現行の plan、price、features のまま保てる。切替の limited-time offers は billing settings。
- 出典: [Introducing The X Subscription](https://x.ai/blog/x-subscription) · [pricing](https://x.ai/pricing) · [models and pricing](https://cursor.com/docs/models-and-pricing) · [x.com/SpaceXSI/status/2109783335296008414](https://x.com/SpaceXSI/status/2109783335296008414) · [x.com/cursor_ai/status/2109783879490191502](https://x.com/cursor_ai/status/2109783879490191502)（2026-10-12）
- 確認: 未

## Tesla 車内 Grok Bot は当面 SuperGrok Heavy

- 内容: Tesla 公式: 車内 Grok Bot は Currently available to SuperGrok Heavy subscribers, with more tiers to follow。
- 出典: [x.com/Tesla/status/2102431173314273633](https://x.com/Tesla/status/2102431173314273633)（2026-09-22）
- 確認: 未

## Elon Musk の投稿: Tesla から Grok Bot

- 内容: Elon Musk の投稿（@bot の告知でも changelog の項目でもない）。本文は Access your Grok Bots from your Tesla!。この投稿は上限も、車種も、software version も書いていない。引用された Sawyer Merritt の投稿（2°。公式ではない）は、text を送れる、各 Bot と話せる、status を見られる、と書く。既存の行は [2026-09-22 の Tesla](./updates.md)（[x.com/Tesla/status/2102430656349544590](https://x.com/Tesla/status/2102430656349544590) · [x.com/Tesla/status/2102431173314273633](https://x.com/Tesla/status/2102431173314273633) · [x.com/elonmusk/status/2102439262507725294](https://x.com/elonmusk/status/2102439262507725294)）。
- 出典: [x.com/elonmusk/status/2132311336210035130](https://x.com/elonmusk/status/2132311336210035130)（2026-12-14） · [Sawyer Merritt（2°）](https://x.com/SawyerMerritt/status/2132280676263026901)（2026-12-14）
- 確認: 未

## quota: Grok Bot 週枠と Cursor Cloud Agent

- 内容: 通常の会話・routine・CUA・shell・MCP は Grok Bot 週枠。例外は Bot が起動した Cursor Cloud Agent のみ Cursor プラン側。
- 出典: [forum.cursor.com/t/can-cursor-clarify-exactly-which-grok-bot-usage-counts-against-the-weekly-pool-vs-cursor-models-other-models/170951](https://forum.cursor.com/t/can-cursor-clarify-exactly-which-grok-bot-usage-counts-against-the-weekly-pool-vs-cursor-models-other-models/170951)（2026-09-10） · [x.com/ChingHanHo/status/2100395137469997112](https://x.com/ChingHanHo/status/2100395137469997112)（2026-09-17）
- 確認: 未

## Grok Heavy の weekly limit と Grok Bot usage は別

- 内容: Grok Heavy の weekly limit を使い切っても Grok Bot usage は別枠。Heavy 枯渇後も Bot SSH で続けた、という報告。
- 出典: [x.com/VibeDrummer/status/2099989791492149469](https://x.com/VibeDrummer/status/2099989791492149469)（2026-09-15）
- 確認: 未

## weekly limit 前に usage の使い方を直す（Ultra への安易なアップグレードを避ける）

- 内容: Grok Bot の weekly limit で Cursor Ultra に上げる前に、公式 docs 由来の使い方ルールを直す。メーターは message 数ではなく agent steps と tokens。曖昧タスクは wander して枠を食う、という要点。
- 出典: [x.com/unicodef1wn/status/2098087818564182038](https://x.com/unicodef1wn/status/2098087818564182038)（2026-09-10）
- 確認: 未

## Grok Heavy の usage pool は 3 つ

- 内容: Grok Heavy 加入では usage pool が Grok Build / Imagine / chat、Grok Bot、Cursor Cloud Agent の 3 つに分かれる。Grok Build の quota のほうが Bot の quota より長持ちするように見えるので、作業を Grok Build に寄せて Bot の quota を温存している、という報告。
- 出典: [x.com/justsomeguy2365/status/2097754146204193122](https://x.com/justsomeguy2365/status/2097754146204193122)（2026-09-09）
- 確認: 未

## コーディング時の token 消費と設定確認

- 内容: Grok Bot でコーディングすると設定次第で token 消費が大きい。設定を確認するガイド記事あり。
- 出典: [x.com/skunky/status/2097424315771994523](https://x.com/skunky/status/2097424315771994523) · [x.com/i/article/2097409599611830272](https://x.com/i/article/2097409599611830272)（2026-09-08）
- 確認: 未

## Cloud Agent 利用上限が UI で見えにくい

- 内容: 開発は Cursor Cloud Agent 経由だと気づいたあと、"You've hit your Cloud Agent usage limit." のメールで上限に達した。limits が Grok Bot UI 上でははっきり見えない、という報告。
- 出典: [x.com/NHv2Pro/status/2096948213282643975](https://x.com/NHv2Pro/status/2096948213282643975)（2026-09-07）
- 確認: 未

## 課金は Grok Bot / Grok Build / Cursor Cloud Agent で別

- 内容: Grok Bot、Grok Build、Cursor Cloud Agent（model selector）は別々の課金だという説明（返信での主張）。
- 出典: [x.com/icebakbum/status/2096507242820612547](https://x.com/icebakbum/status/2096507242820612547)（2026-09-06）
- 確認: 未

## @build の Gemini Helium

- 内容: @build の告知（@bot ではない。changelog の項目ではない）。Grok Build で Gemini Helium が使える。価格は input が 100 万 token あたり $1.50、output が 100 万 token あたり $7.50。
- 出典: [x.com/build/status/2134069587792781466](https://x.com/build/status/2134069587792781466)（2026-12-19）
- 確認: 未

## Enterprise（2026-09-03）

- 内容: Grok / Cursor Enterprise 顧客は今後 2 週間無料で組織を招待できる。既存シートが無いメンバーも含む。
- 出典: [Grok Bot for Enterprise](https://x.ai/news/grok-bot-for-enterprise)（2026-09-03）
- 確認: 未

## Enterprise を live と扱う条件

- 内容: Enterprise は、2 週間の無料ウィンドウ内の Grok または Cursor Enterprise シートでのみ live 扱いすべき、という運用注意。
- 出典: [x.com/johnnynelai/status/2095675192039350349](https://x.com/johnnynelai/status/2095675192039350349)（2026-09-04）
- 確認: 未

## 加入

- 内容: 2026-08-26 の公式発表では、Grok Bot は SuperGrok / SuperGrok Plus / SuperGrok Heavy、Cursor Pro / Pro+ / Ultra、Cursor Teams（Standard と Premium）に含まれる。Enterprise はウェイトリスト。
- 出典: [Grok Bot is now included with more plans](https://x.ai/news/grok-bot-more-plans)（2026-08-26）
- 確認: 未

## 利用量

- 内容: Settings の Usage & Billing（出るアカウントだけ）は、週次の included usage と on-demand usage を見せる。アカウントメニューに Weekly usage が出ることもある。
- 出典: [Settings and notifications](https://docs.x.ai/grok-bot/settings-and-notifications)（2026-08-29 確認）
- 確認: 未

## @bot の友人紹介

- 内容: @bot の告知と公式 docs（changelog の項目ではない。最新は v1.13.1 のまま）。Grok Bot の友人紹介。友人は Premium の 2 週間の無料 trial を得る。米国発行の credit か debit の card が要る。最初の請求の 7 日前に reminder がある。紹介した人は、友人 1 人あたり additional usage credit が $25。暦月 20 人までで、月 $500。足してから 1 年で失効する。週の included limit のあとに使う。現金の価値は無く、更新には使えない。credit は、友人が Grok Bot の中で、既に使っている Gmail か Outlook の account を繋いだとき、すぐ付く。grok.com の Connect Apps は数えない。そうでないときは、友人の最初の支払いを受け取ってから 7 日後。link は、mobile の Grok Bot ではどの chat でも右上の Invite、desktop の Grok Bot では左下の Connect apps の隣の gift icon、web では grok.com/dashboard/referrals。Plus は Grok Bot を含まないので、Plus は web が要る。紹介する人と友人はどちらも米国だけ。友人は Grok が初めて。紹介する人は、The X Subscription の有料の個人 Plus、Premium、Super、または Ultra で、最初の支払いから 24 時間以上。Team plan、古い Grok Build と SuperGrok の plan、App Store と Google Play の購入と upgrade は対象外。
- 出典: [x.com/bot/status/2134352582831165901](https://x.com/bot/status/2134352582831165901)（2026-12-20） · [referral program](https://docs.grok.com/x-subscription/referral-program)（2026-12-18） · [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## アプリ

- 内容: 公式ページごとに書く（4 docs 同一マトリクスは invent しない。Bot changelog 新行は立てない）。[Get started](https://docs.x.ai/grok-bot/get-started) は desktop を macOS / Windows / Linux、mobile は generic（"You can also set up and use Grok Bot on mobile"；iPhone / Android の言及あり、**iPad は無い** — get-started を iPad の 1° にしない）。[overview](https://docs.x.ai/grok-bot/overview) 本文は macOS / Windows / Linux / iOS / Android。iPad の 1° は overview FAQ "Which platforms"、[mobile](https://docs.x.ai/grok-bot/mobile) の "The iOS app also runs on iPad (iPadOS 18 or later)"、[FAQ](https://docs.x.ai/grok-bot/faq) platforms 節。mobile Requirements は iPhone / Android phone。Android は 2026-09-02 に @bot が available on Android と告知。Play Store にはパッケージ `ai.x.grok.bot` の掲載がある。
- 出典: [Get started](https://docs.x.ai/grok-bot/get-started)、[overview](https://docs.x.ai/grok-bot/overview)、[FAQ](https://docs.x.ai/grok-bot/faq)、[Grok Bot for Mobile](https://docs.x.ai/grok-bot/mobile)（2026-09-22 確認）、[x.com/bot/status/2095168633559462197](https://x.com/bot/status/2095168633559462197)（2026-09-02）、[Play Store `ai.x.grok.bot`](https://play.google.com/store/apps/details?id=ai.x.grok.bot)
- 確認: 未

## The X Subscription の unify は完了すると戻せない

- 内容: 切替は任意で、変えるか解約するまで現行プランは続く。既存の Cursor 顧客は、unify せずに tier を変え、teammate を招待できる。例外は Apple App Store 請求のプランで、先に switch が要る。unify は対象の Cursor と Grok を 1 account、1 workspace、1 plan、1 bill にまとめ、個人の X account を足すと X の benefits が付く。完了した unification は永久で、取り消せず、Support も取り消せない。完了後の plan、billing、settings は grok.com/dashboard。開始地点は cursor.com/unify（Cursor）、accounts.x.ai/unify（Grok）、x.com の subscription settings。X から始める経路には Cursor が含まれないので、有料の Cursor は Cursor から始める。team は cursor.com/unify/team。Cursor は owner か admin が始め、既存の Grok team を足すにはその team の owner か billing admin でもある。Grok team からは owner、admin、billing admin。mobile app は既存の支払い者を web へ送る。email は一致しなくてよい。sign in しているその account を繋ぎ、確認前に各 account を見る。work と personal は分ける。違う account なら checkout の前に止めて Support に連絡する。組み合わせられないのは Enterprise と personal、personal と team、組織管理または affiliate の X。各 X account は 1 つの Grok account にしか入らない。未払いまたは past-due の invoice があると進めない。checkout で旧 subscription は解約され、未使用分は prorated refund。例外として、Apple App Store の Cursor はこちらで解約も refund もできないので、iOS Settings で解約し、refund は Apple に求める。App Store の Grok、Grok Bot、X Premium はこちらが解約し、未使用分の refund を Apple に依頼し、金額は Apple が決める。Google Play の Grok、Grok Bot、X Premium は、switch のあと subscriptions を見て、まだ更新する設定ならそこで解約する。Cursor の third-party models（Claude、GPT）はプランに含まれず、API list price で prepaid credit から払う。docs に公開日は無い。
- 出典: [How to unify accounts](https://docs.x.ai/x-subscription/unify-accounts) · [Unification eligibility](https://docs.x.ai/x-subscription/eligibility) · [Do I have to switch?](https://docs.x.ai/x-subscription/do-i-have-to-switch)（2026-10-21 確認）
- 確認: 未

## 1Password for Agents

- 内容: @bot は、共有したい login を承認すると Bot が sign in する、と書く。今後数日でユーザーへロールアウトする。@1Password は 1Password for Agents を発表し、Grok Bot を launch partner に含む。agent が sign-in form に着くと vault の credential を求め、承認すると 1Password が宛先の site へ直接 auto-fill し、agent は credential を見たり持ったりしない。connector に opt-in しない限り、agent は vault に触れない。changelog v0.53.0（September 15, 2026）は、Mac で Marketplace から 1Password を繋ぐ、と書く。今回の投稿はその Mac の Marketplace 接続とは別である。
- 出典: [x.com/bot/status/2113332983226831339](https://x.com/bot/status/2113332983226831339) · [x.com/1Password/status/2113276767582498943](https://x.com/1Password/status/2113276767582498943) · [changelog v0.53.0](https://x.ai/changelog/bot)（2026-10-22 確認）
- 確認: 未

## Vault と、リンクした X account

- 内容: Settings の Vault に login、card、contact info を保存し、sign in と checkout で記入する。Grok Bot 0.75.2 以降。@bot は、一度足すと Bot が覚えておく、と書く。X account について聞くと、X plugin を外していても、リンクした X account 経由で X が繋がる。X を繋ぐと同じ account で X Money も繋がる。
- 出典: [changelog v0.75.5](https://x.ai/changelog/bot) · [x.com/bot/status/2113717946019397910](https://x.com/bot/status/2113717946019397910)（2026-10-23）
- 確認: 未

## changelog v0.75.8 の rule、private file、Team Bot

- 内容: Bot は、確認する card の上で、Auto-review の rule を 1 つ足す、変える、外すことを提案できる。Grok Bot 0.75.2 以降。自分だけが見られる chat では、Bot は private file を聞かないで読む。Team Bot は、share list にいない teammate からは隠れる。
- 出典: [changelog v0.75.8](https://x.ai/changelog/bot)（2026-10-24）
- 確認: 未

## Shared Bot の販売ガードレール

- 内容: SpaceXSI の sales の Shared Bot は、ユーザー自身の permission に加え、敏感な操作への追加の制限で動く。rate limit が大量変更を止める。record の変更は preview してから聞く。承認は専門家に残り、rep は自分の割引を承認できない。基準が曖昧なもの、客が見るものは人が見る。
- 出典: [news](https://x.ai/news/grok-bot-sales) · [x.com/bot/status/2115130760009273501](https://x.com/bot/status/2115130760009273501)（2026-10-27）
- 確認: 未

## changelog v0.77.0 の Permissions、1Password、Vault

- 内容: Settings の Permissions は、Auto-review の rule を Always Ask と Allow without Asking に分ける。1Password は shared vault なしで繋がる。1Password で login ごとに承認すると、Bot の browser に入り、Bot はそれを見ない。Vault の Payments tab で、Bot が最初に使う支払いを選ぶ。購入は毎回自分が承認する。Vault の項目には Hints があり、いつ使うかを書く。Bot は password manager の前に、保存した Vault の login と card を試す。Settings の Import Memory は、ほかの AI assistant の文脈を primary Bot へ入れる。admin は Bot の共有を admin に限れる。
- 出典: [changelog v0.77.0](https://x.ai/changelog/bot)（2026-10-26）
- 確認: 未

## approval card の期限と Vault の card

- 内容: docs（2026-10-29 更新。changelog v0.78.1 より新しい）が、v0.77.0 の「approval card は 30 分（以前は 10）」を置き換える。chat の message から出た approval card はタイマーで切れない。routine かその他の背景作業から出た card は 30 分で切れる。新しい message を送ると、その chat の開いている card は閉じる。Vault に保存した card は checkout で毎回聞かれずに入る。支払いのたびに承認するなら、card を保存しない。Allow rule は 20 まで、Ask first rule は 20 まで、各 1,000 文字まで。両方に合うときは Ask first が勝つ。
- 出典: [approvals](https://docs.x.ai/grok-bot/approvals-security-and-privacy) · [置き換え v0.77.0](https://x.ai/changelog/bot)（2026-10-29）
- 確認: 未

## changelog v0.78.1 の Team Bot

- 内容: Team Bot は Only you に限れる。manager は Configure、Tools で、Team Bot 自身の Vault に login を足せる。
- 出典: [changelog v0.78.1](https://x.ai/changelog/bot)（2026-10-27）
- 確認: 未

## usage が早く尽きるという reply

- 内容: Elon Musk の X reply（changelog ではない。2026-11-02 05:34 JST）。The cost of serving Grok Bot was unsustainably high relative to revenue。リサーチの文脈は、usage meter が Nov 1 の約 13:10 JST から跳ね、changelog の項目も新しい上限の数字もまだ無い。重い仕事の前に usage を見る。
- 出典: [x.com/elonmusk/status/2116992258520064397](https://x.com/elonmusk/status/2116992258520064397)（2026-11-02）
- 確認: 未

## @elonmusk の投稿: usage limit

- 内容: @elonmusk の投稿（@bot の告知でも changelog の項目でもない。最新は v1.13.1 のまま）。2026-12-20 08:28 JST の本文は、Regarding Grok Bot usage limits, we are operating under the principle that either revenue must be at least break even or the user must allow Grok to train on the data. Both losing money AND not being able to train to make Grok better is obviously unsustainable.。2026-12-20 11:21 JST の本文は、There are also usage bugs that are being fixed。
- 出典: [x.com/elonmusk/status/2134430783687499789](https://x.com/elonmusk/status/2134430783687499789)（2026-12-20） · [x.com/elonmusk/status/2134474287478452680](https://x.com/elonmusk/status/2134474287478452680)（2026-12-20） · [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## @bot の weekly limit

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。We've doubled weekly limits for all Grok Bot users through January 4. Enjoy! すべての Grok Bot の利用者の weekly limit を、January 4 まで倍にした。この投稿は、tier の除外も、opt-in も、価格の変更も書いていない。
- 出典: [x.com/bot/status/2135511441415491678](https://x.com/bot/status/2135511441415491678)（2026-12-23）
- 確認: 未

## changelog v0.79.0 の隠れた指示

- 内容: page の隠れた AI 指示は印を付け、従わない。
- 出典: [changelog v0.79.0](https://x.ai/changelog/bot)（2026-11-05）
- 確認: 未

## changelog v1.0.1 の共有 login と learnings

- 内容: Allow Shared Logins がオンなら、owner と Manager は自分の app login を shared connector として共有できる。チームメイトが Team Bot に教えたことは、owner か Manager が Review learnings で承認するまで待つ。Bot の共有は、誰が共有できるかを限れる。
- 出典: [changelog v1.0.1](https://x.ai/changelog/bot)（2026-11-11）
- 確認: 未

## changelog v1.2.0 の承認

- 内容: Auto-review は大きい file と binary file の書き込みも見る。command の approval card は command 全文を出す。prompt の link は、実行の前に確認を求める。
- 出典: [changelog v1.2.0](https://x.ai/changelog/bot)（2026-11-16）
- 確認: 未

## changelog v1.2.3 の tool と connector

- 内容: 各 connector の page で、すべての tool を Always allow、Auto-review、Needs approval、Blocked にできる（Bot 0.70.2 以降）。connector がある site では、Bot は browser の前に connector を使うか、その connect card を出す。
- 出典: [changelog v1.2.3](https://x.ai/changelog/bot)（2026-11-18）
- 確認: 未

## changelog v1.3.0 の org と device

- 内容: org は、メンバーが繋ぐ account を自社 domain に限れる。team admin は、invite link からの参加の前に承認を要せる（Requests tab）。Settings は account の device を一覧し、offline の電話を外せる。Microsoft の work/school sign-in は Teams を繋げる（1.0.1 以降）。
- 出典: [changelog v1.3.0](https://x.ai/changelog/bot)（2026-11-24）
- 確認: 未

## changelog v1.4.0 の approval stack

- 内容: まとまる approval card は、1 つの stack として出て、一度に承認できる。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.4.0 の data broker

- 内容: Bot に data broker の site からの opt-out を頼める。site を確認し、それぞれを Done、Waiting、Blocked と報告する。site が Bot を止めたときは、その画面を出す。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.4.0 の発信番号

- 内容: 確認済みの発信番号は 30 日で期限が切れる。
- 出典: [changelog v1.4.0](https://x.ai/changelog/bot)（2026-11-30）
- 確認: 未

## changelog v1.6.0 の Secure Form

- 内容: Secure Form の見出しは、seller ではなく、中身（例は Payment card）を名指しする。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.6.0 の支払い

- 内容: 保存した card が承認済みで、checkout の合計を確認できないとき、Bot は何も支払われず注文も置かれていないことと、Pay を押せることを言う。
- 出典: [changelog v1.6.0](https://x.ai/changelog/bot)（2026-12-01）
- 確認: 未

## changelog v1.7.0 の order card

- 内容: order card を出す前に、Bot は checkout の必須欄と最終の合計を決め、払う card の billing address を使う。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の Pay

- 内容: Pay を押したあと、Bot は Pay が名指しする card か wallet で払う。その方法で払えないときは、新しい order card を出す。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の bank check

- 内容: bank check が失敗したあと、Bot は新しい order card で Pay を押すまで、支払いをやり直さない。code が拒否されたときは、新しい code を聞く。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.7.0 の Vault

- 内容: page が要する name、address、phone number、email を chat で聞く前に、Bot は Vault がすでに持っているものを記入し、足りないものだけを聞く。
- 出典: [changelog v1.7.0](https://x.ai/changelog/bot)（2026-12-03）
- 確認: 未

## changelog v1.9.0 の cart

- 内容: 商品は Add to cart を出す。cart に何か入ると、chat の header に件数付きの Cart button が出る。Cart は店ごとに項目を並べる。Checkout は Bot に checkout を頼む。Clear cart、Remove、Cancel checkout は menu にある。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の flight

- 内容: flight の詳細は、荷物と変更の規則を書く（例は No change fee）。検索は、頼んだ荷物か変更を含む運賃を出せる。運賃の航空会社 site が記録に無いときは、便名で販売元を調べ、そこで予約する前に聞く。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の購入の承認

- 内容: 聞かれずに購入を承認する場所を聞くと、Bot は Settings、Vault、Payments、Confirm purchases を指す。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.9.0 の Auto-review

- 内容: Auto-review の approval card は、操作の対象 site の名前を出す。
- 出典: [changelog v1.9.0](https://x.ai/changelog/bot)（2026-12-08）
- 確認: 未

## changelog v1.10.0 の自動承認の購入

- 内容: 自動承認の購入は、頼んだ 1 品の注文を、product card を見ていなくても、上限の内なら払える。一致しない注文は Pay を待つ。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の在庫

- 内容: 商品検索は、在庫があるものだけ買うと申し出る。売り切れのものが戻ったら知らせる、とも申し出る。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.10.0 の flight

- 内容: flight の運賃は、自分の通貨で出せる。発券前の cancel は、ticket を待ってから、示された返金のために cancel する。
- 出典: [changelog v1.10.0](https://x.ai/changelog/bot)（2026-12-09）
- 確認: 未

## changelog v1.11.1 の購入の自動承認

- 内容: 購入の自動承認は、chat でオンとオフを切り替えられる。pay now, auto approve でも切り替えられる。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の security key

- 内容: 複数 account の security key では、どの account かを選べる。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の audit log

- 内容: team の audit log は、guardrail と hook が止めたことを記録する。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の Pay と cart

- 内容: 単品の注文の Pay は 24 時間有効である。cart は項目を 14 日残す。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の Auto-review

- 内容: Auto-review は、普通の workspace file の書き込みでは承認を少なくする。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## changelog v1.11.1 の secret

- 内容: secret は、添付した file に入れない。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

## @bot の restaurant の空席

- 内容: @bot の告知（changelog の項目ではない）。Bot は restaurant の空席を live で見られる。写真、review、営業時間のある店を探し、one click で予約できる。頼み方の例は、今夜 2 人で空いている店を探して予約する、である。この投稿は上限を書いていない。
- 出典: [x.com/bot/status/2131832930519711874](https://x.com/bot/status/2131832930519711874)（2026-12-13）
- 確認: 未

## @bot の finances

- 内容: @bot の告知（changelog の項目ではない。28 秒の動画）。Grok Bot の finances の扱いを改善した。balances、spending、transactions は chat か新しい dashboard で見られる。この投稿は上限も価格も書いていない。既存の Finance integration は [2026-09-26 の行](./updates.md)（[x.com/bot/status/2103936247995752705](https://x.com/bot/status/2103936247995752705) · [x.com/bot/status/2103936249832903074](https://x.com/bot/status/2103936249832903074)）。changelog v1.11.1 は、Finance の transaction と spending の card を、同時に 5 カテゴリまで絞れる、と書く（[changelog v1.11.1](https://x.ai/changelog/bot)）。
- 出典: [x.com/bot/status/2132211481181856252](https://x.com/bot/status/2132211481181856252)（2026-12-14）
- 確認: 未

## changelog v1.11.2 の invite link

- 内容: team admin は invite link をオフにできる。コピーした link は効かなくなり、参加は email の invite だけになる。
- 出典: [changelog v1.11.2](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.11.3 の flight

- 内容: flight の検索は、1 時間に 60 回、1 日に 200 回まで。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.11.3 の X Premium

- 内容: X Premium の人は、Bot computer と routine を、weekly allowance 付きで使える。上限に達すると SuperGrok へ上げられる。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.12.1 の Confirm purchases

- 内容: Confirm purchases は Settings › Permissions に移る。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の security key

- 内容: hardware security key の code だけの message は、Looks like a security key press と聞き、Send anyway のあとで送る。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.12.1 の Phone calls

- 内容: team admin に Phone calls の switch がある。初期状態はオン。オフにすると、member の Bot は発信せず、texting line に出ず、member 自身の caller ID を登録しない。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## @bot の Phone calls

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot can now make phone calls in all 50 US states, Canada, and the UK. It can schedule your reservations, stay on hold for you, and dial using your own phone number. 米国 50 州、Canada、UK で電話できる。予約を取り、保留で待ち、自分の電話番号でかける。この投稿は Japan を書いていない。
- 出典: [x.com/bot/status/2135787541269709288](https://x.com/bot/status/2135787541269709288)（2026-12-24）
- 確認: 未

## changelog v1.12.1 の Enterprise

- 内容: Enterprise の team と organization の admin は、desktop の local connector の mode、localhost の allowlist、remote trigger を設定できる。organization の policy の下の team は、その値を Managed by your organization と見る。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.13.1 の Send to bot

- 内容: team admin は、Send to bot で、その insight の対象の Bot に送れる。その Bot が別の Bot を起こし続けるとき、または自分の background の仕事が無駄に自分を起こすとき。Bot はそれを直せる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.13.1 の Optimize usage

- 内容: team member の usage banner は、週の上限の前に Optimize usage を出す。usage を追加で頼んだあと、card は 4 時間 More usage requested と出る。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

## changelog v1.14.0 の flight

- 内容: 別の通貨での flight の検索は、US dollar の運賃も出し、通貨の label を付ける。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未
