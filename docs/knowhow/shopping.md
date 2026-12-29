# shopping

買い物・決済と、承認の置き方。

## X Money または Stripe Link（v0.70.2）

- 内容: changelog は、Bot が X Money または Stripe Link で支払える、と書く。取り消しできない操作（sending、posting、buying、deleting）の前に、Bot は利用者自身のメッセージで承認を確認する。
- 出典: [changelog v0.70.2](https://x.ai/changelog/bot)（2026-10-11）
- 確認: 未

## 出品フロー: Marketplace / eBay 投稿の前に人の承認ゲート

- 内容: Grok Bot で組んだ出品フローの例。相場（comps）から価格を出し、Notion のステータスボード（Draft → Awaiting approval → Listed）に下書きを書き、価格を承認するまで Facebook Marketplace と eBay に投稿しない。住所は許可するまで出品に載せない。
- 出典: [x.com/arangs/status/2097482127629828453](https://x.com/arangs/status/2097482127629828453)（2026-09-09）
- 確認: 未

## 購入は承認の後ろに置く

- 内容: 公式は送信、購入、金銭の移動、削除、公開、本番変更を承認の後ろに置くよう案内している。支払い確認はコンピュータのテイクオーバー（パスワードや 2FA と同じ扱い）。承認は提案中の操作を止めるだけで、すでに完了した作業は戻さない。
- 出典: [Approvals, security, and privacy](https://docs.x.ai/grok-bot/approvals-security-and-privacy)（2026-08-29 確認）
- 確認: 未

## 公式 Haggle Bot の anti-job

- 内容: 公式 Haggle Bot は spend / sign / send（外部メール・Slack 含む）をオペレータの明示 go なしにしない、と marketplace に書いている。調達・決済系 Bot の anti-job の実例。
- 出典: [Haggle Bot](https://x.ai/bot/marketplace/bots/haggle-bot)、[Setting Grok Bot loose on procurement](https://x.ai/news/grok-bot-procurement)（2026-09-04）
- 確認: 未

## 運用ルール（このリポジトリの採用ルール）

- 内容: 決済権限は本物のカードに直結させない。承認なしの自動購入は設定しない。spend / sign / send の explicit go の形は [`docs/process/anti-job.md`](../process/anti-job.md)。
- 出典: 上項の公式境界を、この司令室の規約にしたもの。[Approvals, security, and privacy](https://docs.x.ai/grok-bot/approvals-security-and-privacy)
- 確認: 済（このリポジトリの規約）

## changelog v0.78.1 の product card

- 内容: 買い物の結果は product card。Buy now は、ユーザーが承認する注文を始め、Bot が配送を追う。Shop Pay は Vault の Payments tab で繋げる。
- 出典: [changelog v0.78.1](https://x.ai/changelog/bot) · [x.com/bot/status/2117736249444507834](https://x.com/bot/status/2117736249444507834)（2026-10-27）
- 確認: 未

## @bot の ticket

- 内容: @bot の告知（changelog の項目ではない）。Grok Bot は ticket を one click で買える。近くの movie、concert、game、show を探せる。この投稿は上限も価格も書いていない。changelog にはまだ無く、最新は v1.11.3 のまま。
- 出典: [x.com/bot/status/2133260512884568351](https://x.com/bot/status/2133260512884568351)（2026-12-17） · [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

## changelog v1.12.1 の fraud-check

- 内容: 注文のあと、Bot は店の fraud-check email を自分で確認できる。止まって聞かなくなる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

## changelog v1.13.1 の二度払い

- 内容: computer で仕事中の Bot は、回避できる error や、まだ読み込み中の page を越えて続ける。computer が少しのあいだ答えられないときは待ってやり直す。中断した動作が既に通っていないかを確かめ、二度払わない。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未
