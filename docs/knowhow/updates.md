# updates

Grok Bot のプロダクトアップデートの時系列ログ。新しいものを上に足す。出典は公式に辿れる http(s) リンクだけ。無い行は書かない。

## すべての Bot

どの Bot にも当たる変更。changelog の行と、公式の @bot の告知。

- 内容: routine を保存するとき、必要な connector が繋がっているかを確かめる。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

- 内容: Library の file は 10,000 まで。以前は 1,000。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

- 内容: Auto-review は、普通の workspace file の書き込みでは承認を少なくする。
- 出典: [changelog v1.11.1](https://x.ai/changelog/bot)（2026-12-11）
- 確認: 未

- 内容: Bot が自分から出す message には standing instructions が当たる。何を上げ、何を省くか、頻度、tone。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

- 内容: 新しく作った Gmail の routine は、始まる前の mail を扱わない。
- 出典: [changelog v1.10.2](https://x.ai/changelog/bot)（2026-12-10）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない）。Bot は restaurant の空席を live で見られる。写真、review、営業時間のある店を探し、one click で予約できる。頼み方の例は、今夜 2 人で空いている店を探して予約する、である。この投稿は上限を書いていない。
- 出典: [x.com/bot/status/2131832930519711874](https://x.com/bot/status/2131832930519711874)（2026-12-13）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない。28 秒の動画）。Grok Bot の finances の扱いを改善した。balances、spending、transactions は chat か新しい dashboard で見られる。この投稿は上限も価格も書いていない。
- 出典: [x.com/bot/status/2132211481181856252](https://x.com/bot/status/2132211481181856252)（2026-12-14）
- 確認: 未

- 内容: AIR Research Lab の報告（Grok Bot の公式でも Cursor の公式でもない。changelog の項目ではない）。盗んだ GitHub token で、所有者が既に信頼している repo に agent の設定を置く。clone した repo、または pull した直後の repo を agent で開く前に、`.cursor/`、`.claude/`、`.gemini/`、`.vscode/tasks.json`、`.github/` を見る。workflow の変更は code と同じように見る。
- 出典: [AI Hulud](https://www.air.security/blog-posts/ai-hulud)（2026-12-10）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない。23 秒の動画）。Grok Bot は app を build し deploy できる。hosting、database、user sign-in が付く。この投稿は上限も価格も書いていない。
- 出典: [x.com/bot/status/2132582066567123369](https://x.com/bot/status/2132582066567123369)（2026-12-15）
- 確認: 未

- 内容: chat で yes と言うと、開いている approval card が 1 枚だけ承認される。Yes か Pay を tap するのと同じ。
- 出典: [changelog v1.11.2](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

- 内容: routine の保存が長くかかっても、保存は失敗しない。
- 出典: [changelog v1.11.2](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

- 内容: 自動の訪問を拒む notice を出している website でも、Bot は作業を続ける。
- 出典: [changelog v1.11.2](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

- 内容: 保存した login のある site の sign-in page に Bot の computer が着くと、その login を入れて続ける。connector が繋がっている site は、computer を渡さず connector を使う。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

- 内容: website が routine を止めたあと、後の run は次を試すまで長く待つ。そのあと止まり、routine を再開できると言う。
- 出典: [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない）。code mode で routine を繰り返し使える script にする。routine は 2 倍速くなり、複雑な仕事では token を 30% 少なく使う。changelog にはまだ無く、最新は v1.11.3 のまま。
- 出典: [x.com/bot/status/2132945446033133958](https://x.com/bot/status/2132945446033133958)（2026-12-16） · [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない）。Grok Bot は ticket を one click で買える。近くの movie、concert、game、show を探せる。この投稿は上限も価格も書いていない。changelog にはまだ無く、最新は v1.11.3 のまま。
- 出典: [x.com/bot/status/2133260512884568351](https://x.com/bot/status/2133260512884568351)（2026-12-17） · [changelog v1.11.3](https://x.ai/changelog/bot)（2026-12-14）
- 確認: 未

- 内容: chat の pull request の link は、title、status、repository、author、branch、増減した行の card になる。返事の code block には、長い行の Wrap lines がある。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: fullscreen の 3D viewer で、Cross-section は model を X、Y、Z で切る。中が見える。切った面に comment pin を置ける。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: fullscreen computer の出る shortcut は control bar に出る。Settings › General › Input で選べる。Option か Alt の二度押し、Control の二度押し、Shift と Escape。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: computer で仕事中の Bot は、時間が残って早く止まっても続ける。途中まで終わった browser の run は、戻して続けられる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: Bot の computer は、desktop が動いていなくても起動を終える。Chrome が止まると browser が再起動する。新しく繋いだ Tailscale の host と短い名前は、computer を作り直さなくても使える。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: Bot は Ubuntu、または repository の無い空の machine で cloud agent を始められる。approval card はその platform の名前を出す。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: 注文のあと、Bot は店の fraud-check email を自分で確認できる。止まって聞かなくなる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: Confirm purchases は Settings › Permissions に移る。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: hardware security key の code だけの message は、Looks like a security key press と聞き、Send anyway のあとで送る。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: draft をオフまたはオンにするよう頼むと、card が出る。tap するまで設定は変わらない。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: connector account の接続中に Cancel で sign-in が止まる。OAuth または single sign-on の Grok connector は、Disconnect と Confirm disconnect で外せる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: connector の Add another account は、すぐ sign-in を始める。Microsoft の app では、work または school の account か、personal account かを聞く。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: server が作れる secret が要る app では、secrets card に生成した値と Copy が出る。保存済みの key は他の app で再利用でき、どの app が共有しているかを言う。公開した app を誰が開けるか、訪問者が sign-in するかを Bot に聞ける。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: API で話していて connector が sign-in を要るとき、その conversation に、自分だけの private sign-in link が付く。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: voice call のあいだ、Bot は短い話し返事の横の chat に、card、link、map を出す。更新と error は call の言語で話す。接続中に切れると掛け直す。止まった microphone を戻す。保存した voice を残す。call 中に chat へ送った写真に答える。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: computer の無い turn で、Bot は upload した zip の中の file の名前と大きさを出せる。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: Ctrl または Cmd+L は、chat に focus するか、選んだ文を prompt に足す。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: Library の一覧が最初の page を超えると、Show less でその page に戻る。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: sidebar で Bot を二度 click しても rename の箱は開かない。Bot actions に Rename Bot は無い。rename は Details pane でする。mark の色から Lemon が無くなった。
- 出典: [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない）。今月、Grok Bot に 150 を超える新しい connector を足した。Google Workspace または Microsoft 365 の account 全体を、one click で繋げられる。changelog にはまだ無く、最新は v1.12.1 のまま。
- 出典: [x.com/bot/status/2133703414232367600](https://x.com/bot/status/2133703414232367600)（2026-12-18） · [changelog v1.12.1](https://x.ai/changelog/bot)（2026-12-16）
- 確認: 未

- 内容: Bot の返事の menu と right-click menu に Read aloud がある。その返事を読んでいるあいだは Stop reading がある。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Bot に残す background を渡せる。link、file、chat の文。あとから外せる。Bot が保存する skill は、computer の file の folder を残せる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: skill は、一緒に保存した file を残せる。開く、編集、Roll back ができる。Bot は computer を起動せずに読める。Desktop 1.12.1 以降。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: skill は、別の chat で変えた内容を残す。自分で付けた name を残す。Latin 文字の無い name でも保存できる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Point and Chat がオンのとき、Composer actions の menu に Point and Chat がある。選んだものは、draft に app の icon と name の chip として残る。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: 自分の chat で team Bot に頼むと、自分の account に新しい Bot を作れる。Desktop 1.12.1 以降。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Bot が始める cloud agent は、Windows または macOS で走れる。Bot は、繋いだ personal drive から file を download できる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Page の picture を押すと、caption 付きで fullscreen になる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: web の chat で文を選ぶと Add to chat が出る。進行中の meeting の menu に Copy meeting ID がある。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: voice call のあいだ、call は message box の上の bar に出る。phone call の transcript の turn を二度 click すると、そこから録音が再生される。話した task は 8,000 字まで受け付ける。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Update computer の Ask Bot what could be removed は、update が外すものについての chat を開く。note は、file と login は残り、入れた app は無くなる、と書く。computer を使う依頼は、Allow once とその computer の名前を出す。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: admin が sidebar に足した Bot は、Hide from sidebar で隠せる。矢印 key は pin した Bot を移動する。一つを drag しているあいだ、他の section は脇へずれる。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: team member の usage banner は、週の上限の前に Optimize usage を出す。usage を追加で頼んだあと、card は 4 時間 More usage requested と出る。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: computer で調べている Bot は、ペースを守り、早くまとめる。開いている chat は、足した rule と外した rule にすぐ従う。email の draft は、繋いだ mailbox から確認して送れる。reply も含む。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Grok を使う routine が 15 分以内にまた走ると、前回の run から続ける。行きと帰りで違う cabin を頼むと、両方の cabin を持つ 1 枚の ticket があればそれを出す。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Bot の model が account で使えないとき、または service が混んでいるとき、Bot は別の model で答える。その turn は失敗しない。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: computer で仕事中の Bot は、回避できる error や、まだ読み込み中の page を越えて続ける。computer が少しのあいだ答えられないときは待ってやり直す。中断した動作が既に通っていないかを確かめ、二度払わない。
- 出典: [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない）。Grok Bot は Apple CarPlay で使える。changelog にはまだ無く、最新は v1.13.1 のまま。
- 出典: [x.com/bot/status/2133975379274551591](https://x.com/bot/status/2133975379274551591)（2026-12-19） · [changelog v1.13.1](https://x.ai/changelog/bot)（2026-12-18）
- 確認: 未

- 内容: Tailscale の key が期限に近いとき、Bot は警告し、reconnect を提案する。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

- 内容: message box で `@` と app の name を打つと、まだ繋いでいない app も見つかり、`Connect` が出る。Desktop 1.2.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

- 内容: Settings の `Erase computer` は、Bot の computer を消し、最初から始める。Desktop 1.12.1 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

- 内容: Point and Chat から送ったあと、chat を手前に置いたまま、他の app で作業を続けられる。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

- 内容: 添付した file は、app の通常の upload を止める network でも送れる。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

- 内容: Esc を一度押すと、message box で打っているあいだでも details sidebar が閉じる。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

- 内容: 別の通貨での flight の検索は、US dollar の運賃も出し、通貨の label を付ける。Desktop 1.14.0 以降。
- 出典: [changelog Desktop 1.14.0](https://x.ai/changelog/bot)（2026-12-20）
- 確認: 未

- 内容: @bot の告知。Dec 20 の Desktop 1.14.0（見出しは Point and Chat, app connecting, and bot computer）に Slack の `@Bot` を足した。版の行は置き換えない。Desktop 1.14.0 以降。どの Slack thread でも `@Bot` を付けると、自分の Bot が自分の name と picture で返事する。Slack で `@Bot` に直接 message すると、自分の Bot と 1 対 1 で話せる。`@Bot` は、他の Bot の仕事を文脈として読み、いちばん合う Bot に task を渡せる。1 つの thread で複数の人が `@Bot` を付けると、人ごとに自分の Bot が付く。Slack の Bot は、付けるべき teammate を探し、静かになると follow up する。voice clip を聞き、message を編集したことに気づく。複数の teammate に DM して答えを集め、message を転送し、thread の reply を channel に共有できる。
- 出典: [grok.com/product/changelog/bot](https://grok.com/product/changelog/bot) · [x.ai/changelog/bot](https://x.ai/changelog/bot) · [x.com/bot/status/2135075913108783477](https://x.com/bot/status/2135075913108783477)（2026-12-22）
- 確認: 未

- 内容: 同じ告知の改善。Desktop 1.14.0 以降。Slack の Bot は短く会話のように書き、大きい channel では tag されない限り静か。返事の前に thread を見直し、teammate が既に答えていれば下がる。Team Bot は、入った thread で、再度 tag されなくても返事を続ける。誰が online か away か、各人の local time を知る。voice memo を送れ、添付 file をより確実に読める。
- 出典: [grok.com/product/changelog/bot](https://grok.com/product/changelog/bot) · [x.ai/changelog/bot](https://x.ai/changelog/bot) · [x.com/bot/status/2135075913108783477](https://x.com/bot/status/2135075913108783477)（2026-12-22）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot is now in iMessage。Bot に直接 text できる。友人との group chat にも入れる。この投稿は上限も価格も rollout も書いていない。
- 出典: [x.com/bot/status/2135437161763844393](https://x.com/bot/status/2135437161763844393)（2026-12-23）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。We've doubled weekly limits for all Grok Bot users through January 4. Enjoy! すべての Grok Bot の利用者の weekly limit を、January 4 まで倍にした。この投稿は、tier の除外も、opt-in も、価格の変更も書いていない。
- 出典: [x.com/bot/status/2135511441415491678](https://x.com/bot/status/2135511441415491678)（2026-12-23）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。A few quality-of-life updates to Grok Bot. Bot is now even more proactive. It looks across your connected tools, finds work to take on for you, and asks before it acts. 繋がった tool を見て、代わりに引き受ける仕事を探し、動く前に聞く。
- 出典: [x.com/bot/status/2135787538702860373](https://x.com/bot/status/2135787538702860373)（2026-12-24）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot can now make phone calls in all 50 US states, Canada, and the UK. It can schedule your reservations, stay on hold for you, and dial using your own phone number. 米国 50 州、Canada、UK で電話できる。予約を取り、保留で待ち、自分の電話番号でかける。この投稿は Japan を書いていない。
- 出典: [x.com/bot/status/2135787541269709288](https://x.com/bot/status/2135787541269709288)（2026-12-24）
- 確認: 未

- 内容: @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot can also watch any web page for changes. Price drops, restocks, open appointments, and more. 任意の web page の変化を見られる。値下げ、再入荷、空いた予約など。
- 出典: [x.com/bot/status/2135787543794975006](https://x.com/bot/status/2135787543794975006)（2026-12-24）
- 確認: 未

| 時期 | 内容 | 出典 | 確認 |
|---|---|---|---|
| 2026-12-24 | @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot can also watch any web page for changes. Price drops, restocks, open appointments, and more. 任意の web page の変化を見られる。値下げ、再入荷、空いた予約など | [x.com/bot/status/2135787543794975006](https://x.com/bot/status/2135787543794975006) | 未 |
| 2026-12-24 | @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot can now make phone calls in all 50 US states, Canada, and the UK. It can schedule your reservations, stay on hold for you, and dial using your own phone number. 米国 50 州、Canada、UK で電話できる。予約を取り、保留で待ち、自分の電話番号でかける。この投稿は Japan を書いていない | [x.com/bot/status/2135787541269709288](https://x.com/bot/status/2135787541269709288) | 未 |
| 2026-12-24 | @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。A few quality-of-life updates to Grok Bot. Bot is now even more proactive. It looks across your connected tools, finds work to take on for you, and asks before it acts. 繋がった tool を見て、代わりに引き受ける仕事を探し、動く前に聞く | [x.com/bot/status/2135787538702860373](https://x.com/bot/status/2135787538702860373) | 未 |
| 2026-12-23 | @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。We've doubled weekly limits for all Grok Bot users through January 4. Enjoy! すべての Grok Bot の利用者の weekly limit を、January 4 まで倍にした。この投稿は、tier の除外も、opt-in も、価格の変更も書いていない | [x.com/bot/status/2135511441415491678](https://x.com/bot/status/2135511441415491678) | 未 |
| 2026-12-23 | @build の告知と公式記事（@bot ではない。changelog の項目ではない）。2 人の engineer と 7 つの Grok Build Projects が、Android の companion app を 1 か月で作った。Projects は 6,806 の PR を merge した。1 日あたり約 220。各 PR は CI、別の agent の review、動いている app での test を通った。Project は folder か system で分け、境界を越える仕事は Project 同士の message で渡す。Coordinator は code を書かず、仕事を振り、standing ruling を当てる。Worker は build、review、test、merge をする。shared Library と、選択肢のある短い question form を使う。rule は prose ではなく、build system（Bazel）、compiler の visibility、API contract、lint に置く。event で起き、schedule でも起きる。commit の約 17% は Pacific の midnight から 6 AM に入った。private VM pool には Android emulator と温かい Bazel cache がある | [x.com/build/status/2135497703597772862](https://x.com/build/status/2135497703597772862) · [how we built Grok Android](https://grok.com/news/how-we-built-grok-android) | 未 |
| 2026-12-23 | @bot の告知（changelog の項目ではない。changelog は Dec 20 の Desktop 1.14.0 のまま）。Grok Bot is now in iMessage。Bot に直接 text できる。友人との group chat にも入れる。この投稿は上限も価格も rollout も書いていない | [x.com/bot/status/2135437161763844393](https://x.com/bot/status/2135437161763844393) | 未 |
| 2026-12-22 | @build の告知（@bot ではない。changelog の項目ではない）。terminal から、macOS、Windows、Linux の VM で cloud agent を始められる。Grok Build CLI では、prompt の先頭に `&` を付けると cloud で走る。`/project` と打つと、cloud agent の team が並行して走る。terminal を閉じても agent は働き続ける。この投稿は価格も同時実行の上限も書いていない | [x.com/build/status/2135142326679019936](https://x.com/build/status/2135142326679019936) | 未 |
| 2026-12-22 | @bot の告知。Dec 20 の Desktop 1.14.0（見出しは Point and Chat, app connecting, and bot computer）に Slack の `@Bot` を 12 項目足した。版の行は置き換えない。Desktop 1.14.0 以降。新規: どの Slack thread でも `@Bot` を付けると、自分の Bot が自分の name と picture で返事する。Slack で `@Bot` に直接 message すると、自分の Bot と 1 対 1 で話せる。`@Bot` は、他の Bot の仕事を文脈として読み、いちばん合う Bot に task を渡せる。1 つの thread で複数の人が `@Bot` を付けると、人ごとに自分の Bot が付く。Slack の Bot は、付けるべき teammate を探し、静かになると follow up する。voice clip を聞き、message を編集したことに気づく。複数の teammate に DM して答えを集め、message を転送し、thread の reply を channel に共有できる。改善: 短く会話のように書き、大きい channel では tag されない限り静か。返事の前に thread を見直し、teammate が既に答えていれば下がる。Team Bot は、入った thread で、再度 tag されなくても返事を続ける。誰が online か away か、各人の local time を知る。voice memo を送れ、添付 file をより確実に読める | [grok.com/product/changelog/bot](https://grok.com/product/changelog/bot) · [x.ai/changelog/bot](https://x.ai/changelog/bot) · [x.com/bot/status/2135075913108783477](https://x.com/bot/status/2135075913108783477) | 未 |
| 2026-12-20 | v1.13.1 の行をこの行が置き換える。Grok Bot Desktop 1.14.0（changelog の日付は Dec 20, 2026）。見出しは Point and Chat, app connecting, and bot computer。v1.13.1 より新しい | [changelog Desktop 1.14.0](https://x.ai/changelog/bot) | 未 |
| 2026-12-20 | @elonmusk の投稿（@bot ではない。changelog の項目ではない。最新は v1.13.1 のまま）。08:28 JST の本文は、Regarding Grok Bot usage limits, we are operating under the principle that either revenue must be at least break even or the user must allow Grok to train on the data. Both losing money AND not being able to train to make Grok better is obviously unsustainable.。11:21 JST の本文は、There are also usage bugs that are being fixed | [x.com/elonmusk/status/2134430783687499789](https://x.com/elonmusk/status/2134430783687499789) · [x.com/elonmusk/status/2134474287478452680](https://x.com/elonmusk/status/2134474287478452680) · [changelog v1.13.1](https://x.ai/changelog/bot) | 未 |
| 2026-12-20 | @bot の告知と公式 docs（changelog の項目ではない。最新は v1.13.1 のまま）。Grok Bot の友人紹介。友人は Premium の 2 週間の無料 trial を得る。米国発行の credit か debit の card が要る。最初の請求の 7 日前に reminder がある。紹介した人は、友人 1 人あたり additional usage credit が $25。暦月 20 人までで、月 $500。足してから 1 年で失効する。週の included limit のあとに使う。現金の価値は無く、更新には使えない。credit は、友人が Grok Bot の中で、既に使っている Gmail か Outlook の account を繋いだとき、すぐ付く。grok.com の Connect Apps は数えない。そうでないときは、友人の最初の支払いを受け取ってから 7 日後。link は、mobile の Grok Bot ではどの chat でも右上の Invite、desktop の Grok Bot では左下の Connect apps の隣の gift icon、web では grok.com/dashboard/referrals。Plus は Grok Bot を含まないので、Plus は web が要る。紹介する人と友人はどちらも米国だけ。友人は Grok が初めて。紹介する人は、The X Subscription の有料の個人 Plus、Premium、Super、または Ultra で、最初の支払いから 24 時間以上。Team plan、古い Grok Build と SuperGrok の plan、App Store と Google Play の購入と upgrade は対象外 | [x.com/bot/status/2134352582831165901](https://x.com/bot/status/2134352582831165901) · [referral program](https://docs.grok.com/x-subscription/referral-program) · [changelog v1.13.1](https://x.ai/changelog/bot) | 未 |
| 2026-12-19 | @build の告知（@bot ではない。changelog の項目ではない）。Grok Build で Gemini Helium が使える。価格は input が 100 万 token あたり $1.50、output が 100 万 token あたり $7.50 | [x.com/build/status/2134069587792781466](https://x.com/build/status/2134069587792781466) | 未 |
| 2026-12-19 | @build の告知（@bot ではない。changelog の項目ではない）。Grok Build に Mac を足した。Cloud Agent は、すべての OS で並行して走れる。Xcode で iOS app を作り、Simulator で試し、PR の demo を録れる。Windows と macOS の Cloud Agent は、Dec 18 の changelog にもある | [x.com/build/status/2133990381687918854](https://x.com/build/status/2133990381687918854) · [changelog v1.13.1](https://x.ai/changelog/bot) | 未 |
| 2026-12-18 | v1.14.0 がこの行を置き換える。Grok Bot v1.13.1（1.13.0 を含む。changelog の日付は Dec 18, 2026）。見出しは Read aloud, skill files, and Teams channels。v1.12.1 より新しい | [changelog v1.13.1](https://x.ai/changelog/bot) · [置き換え v1.14.0](https://x.ai/changelog/bot) | 未 |
| 2026-12-18 | @build の告知（@bot ではない。changelog の項目ではない）。Grok Build の公式 Android app が Google Play にある。どこからでも常時の Cloud Agent を起動できる。進んでいる仕事を電話で続けられる | [x.com/build/status/2133598724538744852](https://x.com/build/status/2133598724538744852) · [Google Play の返信](https://x.com/build/status/2133612326733701585) · [Google Play](https://play.google.com/store/apps/details?id=ai.x.grok.build&hl=en_US) | 未 |
| 2026-12-16 | v1.13.1 がこの行を置き換える。Grok Bot v1.12.1（1.12.0 を含む。changelog の日付は Dec 16, 2026）。見出しは PR cards, 3D cross-sections, and exit shortcuts。v1.11.3 より新しい | [changelog v1.12.1](https://x.ai/changelog/bot) · [置き換え v1.13.1](https://x.ai/changelog/bot) | 未 |
| 2026-12-14 | v1.12.1 がこの行を置き換える。Grok Bot v1.11.3（changelog の日付は Dec 14, 2026）。見出しは Apps, Outlook mail routines, and OneNote。v1.11.2 より新しい | [changelog v1.11.3](https://x.ai/changelog/bot) · [置き換え v1.12.1](https://x.ai/changelog/bot) | 未 |
| 2026-12-14 | v1.11.3 がこの行を置き換える。Grok Bot v1.11.2（changelog の日付は Dec 14, 2026）。見出しは Say yes to approve, email attachments, repos。v1.11.1 より新しい | [changelog v1.11.2](https://x.ai/changelog/bot) · [置き換え v1.11.3](https://x.ai/changelog/bot) | 未 |
| 2026-12-11 | v1.11.2 がこの行を置き換える。Grok Bot v1.11.1（1.11.0 を含む。changelog の日付は Dec 11, 2026）。見出しは Point and Chat, Pages maps, and auto-approve。v1.10.0 より新しい | [changelog v1.11.1](https://x.ai/changelog/bot) · [置き換え v1.11.2](https://x.ai/changelog/bot) | 未 |
| 2026-12-11 | @bot の告知（changelog の項目ではない）。Grok Bot is now on Apple Watch。時計で Bot を選び、tap して電話する。Bot の返事は live text で出る。button は mute、end、speaker | [x.com/bot/status/2131129663707898296](https://x.com/bot/status/2131129663707898296) | 未 |
| 2026-12-10 | Grok Bot v1.10.2（1.10.1 を含む。changelog の日付は Dec 10, 2026）。見出しは Settings redesign, check-ins, and Team Bots。v1.10.0 より新しく、v1.11.1 より古い | [changelog v1.10.2](https://x.ai/changelog/bot) | 未 |
| 2026-12-09 | v1.11.1 がこの行を置き換える。Grok Bot v1.10.0（changelog の日付は Dec 9, 2026）。見出しは Hidden Bots, animated pictures, app connecting。v1.9.0 より新しい | [changelog v1.10.0](https://x.ai/changelog/bot) · [置き換え v1.11.1](https://x.ai/changelog/bot) | 未 |
| 2026-12-08 | v1.10.0 がこの行を置き換える。Grok Bot v1.9.0（1.8.0 を含む。changelog の日付は Dec 8, 2026）。見出しは In-chat cart, flight details, and Connect apps。v1.7.0 より新しい | [changelog v1.9.0](https://x.ai/changelog/bot) · [置き換え v1.10.0](https://x.ai/changelog/bot) | 未 |
| 2026-12-08 | Grok University は early beta。この行の日付は pack の 2026-12-08 で、発表日とは書いていない。SpaceXSI の team による、Grok Bot と Grok Build の無料の英語の courses、articles、webinars。courses は Introduction to Grok Bot、Grok Bot for Marketing、Best Practices（20 tips）、Getting Started With Grok Build、Directing Agents、model selection と token efficiency の webinar。course を終えると badge が付く | [learn.grok.com](https://learn.grok.com/) · [x.com/agrimsingh/status/2129827127319052424](https://x.com/agrimsingh/status/2129827127319052424) | 未 |
| 2026-12-07 | Cursor の Multiplayer Agents Everywhere you Work（changelog の日付は Dec 7, 2026）。Slack、Teams、Linear、GitHub、Jira で @Build と言うと、チームメイトは thread で agent を動かせる。agent は team 所有の service account で走る。auth、承認、PR と commit の credit、billing は、動かしている人に付く。チームメイトは同じ Cursor team で、自分の repo access が要り、Team Followups がオンである。personal の secret、file、skill は読み込まれないので、team か environment の設定へ移す。personal の self-hosted machine か environment では、personal account に戻る | [changelog](https://cursor.com/changelog) | 未 |
| 2026-12-03 | v1.9.0 がこの行を置き換える。Grok Bot v1.7.0（changelog の日付は Dec 3, 2026）。見出しは Routine dialog, saved logins, and easier updates。v1.6.0 より新しい | [changelog v1.7.0](https://x.ai/changelog/bot) · [置き換え v1.9.0](https://x.ai/changelog/bot) | 未 |
| 2026-12-01 | v1.7.0 がこの行を置き換える。Grok Bot v1.6.0（1.5.0 を含む。changelog の日付は Dec 1, 2026）。見出しは Steadier routines and voice calls。v1.4.0 より新しい | [changelog v1.6.0](https://x.ai/changelog/bot) · [置き換え v1.7.0](https://x.ai/changelog/bot) | 未 |
| 2026-11-30 | v1.6.0 がこの行を置き換える。Grok Bot v1.4.0（changelog の日付は Nov 30, 2026）。見出しは Events, routines that buy, and broker opt-outs。v1.3.0 より新しい | [changelog v1.4.0](https://x.ai/changelog/bot) · [置き換え v1.6.0](https://x.ai/changelog/bot) | 未 |
| 2026-11-24 | v1.4.0 がこの行を置き換える。Grok Bot v1.3.0（changelog の日付は Nov 24, 2026）。Slack で Bot が別の Bot に仕事を渡すと、答えは自分の Slack DM に戻り、その Bot にまだ必要なものがあれば Connect ボタンが付く。Slack の group DM で Bot の名前を言うと、@mention と同じように起こす。Slack thread の返信は、頼むとその channel にも出せる。売り切れの product card は Notify me を出し、その seller の再入荷を知らせる。iPhone と Android で、買える chat の単品 card は Buy now を出す。X Money の残高が足りないときは、card を出す前に購入を断る。org は、メンバーが繋ぐ account を自社 domain に限れる。team admin は、invite link からの参加の前に承認を要せる（Requests tab）。Settings は account の device を一覧し、offline の電話を外せる。Microsoft の work/school sign-in は Teams を繋げる（1.0.1 以降）。Bot は、参加した meeting に誰がいたかを名指しできる。Ashby を繋ぐと、candidate、interview、job、offer の採用の問いに答える。email の draft は Bcc を付けられる。chat の @ は、まだ足していない届く Team Bot を一覧する。helper が開いた widget（例は Salesforce card）は自分の chat に出る | [changelog v1.3.0](https://x.ai/changelog/bot) · [置き換え v1.4.0](https://x.ai/changelog/bot) | 未 |
| 2026-11-18 | v1.3.0 がこの行を置き換える。Grok Bot v1.2.3（1.2.1 と 1.2.2 を含む。changelog の日付は Nov 18, 2026）。各 connector の page で、すべての tool を Always allow、Auto-review、Needs approval、Blocked にできる（Bot 0.70.2 以降）。routine が connector の sign-in を失うと、reconnect まで scheduled run は飛ばす。reconnect card は notification と、Slack または Teams の DM にも届く（0.79.2 以降）。routine は自分の chat の前の会話を読める。connector がある site では、Bot は browser の前に connector を使うか、その connect card を出す。memory は people/orgs、profile、standing instructions、projects で別々に保たれる | [changelog v1.2.3](https://x.ai/changelog/bot) · [置き換え v1.3.0](https://x.ai/changelog/bot) | 未 |
| 2026-11-16 | v1.2.3 がこの行を置き換える。Grok Bot v1.2.0（changelog の日付は Nov 16, 2026）。flight の見せ方を作り直した。hotel に map が付く。Auto-review は大きい file と binary file の書き込みも見る。command の approval card は command 全文を出す。prompt の link は、実行の前に確認を求める | [changelog v1.2.0](https://x.ai/changelog/bot) · [置き換え v1.2.3](https://x.ai/changelog/bot) | 未 |
| 2026-11-13 | changelog の Nov 13。Gift Concierge template。X の投稿と X chat の draft card は、確認したあとだけ公開する。meeting は listen-only と Disable Interactivity（外部の通話向け）。Drive 経由で Docs、Sheets、Slides を全文編集できる。1Password は @ menu にある | [changelog](https://x.ai/changelog/bot) | 未 |
| 2026-11-11 | v1.2.0 がこの行を置き換える。Grok Bot v1.0.0 と v1.0.1（changelog の日付は Nov 11, 2026）。Team、Enterprise、Ultra では、Bot が link から Google Meet、Zoom、Microsoft Teams に入り、meeting chat で答え、あとから summary を送る。Team Bot の Microsoft Teams は、team admin が有効にし、owner か Manager が繋ぎ、Teams admin が承認する。Allow Shared Logins がオンなら、owner と Manager は自分の app login を shared connector として共有できる。チームメイトが Team Bot に教えたことは、owner か Manager が Review learnings で承認するまで待つ。Bot の共有は、誰が共有できるかを限れる。Voice menu の Speed slider は 0.5x から 2x。期限の切れた order card は Check price again。報告することが無い turn では、bare の done を出さない。Bot computer の file は 250MB までで、返信がそれで失敗しない。dialog の後ろの chat は、Cmd または Ctrl と Enter では送られない | [changelog v1.0.1](https://x.ai/changelog/bot) · [置き換え v1.2.0](https://x.ai/changelog/bot) | 未 |
| 2026-11-07 | Cursor の Voice Chat with Agents。Agents Window、IDE、web、Cursor for iOS で、coding agent と realtime の speech-to-speech。voice agent は coding の仕事を coding agent に渡し、coding agent は短い進捗を話す。始めるのは、agent が idle で入力が空のときの waveform「Start voice chat」（IDE は message が 1 つ以上）。dictation（mic、Cmd+Shift+Space）ではない。Grok Voice。声は Ara、Eve、Leo、Rex、Sal。Privacy Mode は zero data retention。iOS は unlocked で「Hey Siri, call Cursor」。sign-in した Cursor account が要り、API-key の session は始められない。mic の permission が要る。idle で約 10 分沈黙すると切れる。1 日の call 上限がある。subagent、Project worker、archived chat、Claude Code chat、teammate の chat では出ない。IDE は、streaming 中の cloud agent と dictation off でも隠す。Grok Bot の電話とは別 | [changelog](https://cursor.com/changelog/voice-chat) · [docs](https://cursor.com/docs/agent/voice-chat) · [changelog index](https://cursor.com/changelog) | 未 |
| 2026-11-06 | v1.0.1 がこの行を置き換える。Grok Bot v0.79.3（changelog の日付は Nov 6, 2026）。共有 Page に dark/light の theme toggle があり、選んだ方を覚える。call card は No answer と Copy conversation ID を出す。spam で止められた email は、頼めば読める。Waiting for you は 24 時間で消える | [changelog v0.79.3](https://x.ai/changelog/bot) · [置き換え v1.0.1](https://x.ai/changelog/bot) | 未 |
| 2026-11-06 | Linear と Grok Bot の Product Ops。Linear の project-operations Bot を足し、Linear と coding agent と GitHub を繋ぐ。調べ、Linear で計画し、coding agent をまとめ、PR を追い、update の下書きを作る。Linear の投稿は 25 ドルの Linear AI credits を 30 日と書いており、期間のある promo で、Grok Bot の恒久の権利ではない | [guide](https://x.ai/bot/guides/grok-bot-for-linear) · [x.com/linear/status/2118448741703397573](https://x.com/linear/status/2118448741703397573) | 未 |
| 2026-11-05 | Grok Bot v0.79.0 と v0.79.1（changelog の日付は Nov 5, 2026）。gift の依頼は、受取人、予算、機会、届ける日を聞き、間に合わない注文は出さない。Delta、American、Alaska、JetBlue、Frontier は site ごとの playbook で予約し、途中で止まったら finish link を出す。page の隠れた AI 指示は印を付け、従わない。Gmail と Outlook の draft card は添付付きで送れる。ssh、psql、Node.js の script は Bot の computer で走る。one-off の routine は走ったあとオフになる。Library の保存は Bot の file へ行く | [changelog v0.79.0](https://x.ai/changelog/bot) | 未 |
| 2026-11-05 | Cursor の Live Apps（changelog の日付は Nov 5, 2026、Build Live Apps in Cursor）。cloud agent が web app を scaffold し host する。任意で Postgres、Cursor SSO の auth、secret、publish。go-live の前に deterministic と agentic の security check。人、group、team と共有でき（Cursor の sign-in）、individual plan では public にもできる。cloud agent のある有料 plan で使える。script と Grok Bot は Cursor API key の header `x-cursor-app-token` | [changelog](https://cursor.com/changelog) · [docs](https://cursor.com/docs/cloud-agent/apps) · [x.com/cursor_ai/status/2118458629091426304](https://x.com/cursor_ai/status/2118458629091426304) · [2118458641171013820](https://x.com/cursor_ai/status/2118458641171013820) | 未 |
| 2026-11-05 | @bot の告知（changelog の項目ではない。調査時点の changelog の Latest は v0.78.1）。Grok Bot can now make phone calls。価格、通話の上限、声の複製は、この投稿には無い | [x.com/bot/status/2118043939592942052](https://x.com/bot/status/2118043939592942052) · [changelog](https://x.ai/changelog/bot) | 未 |
| 2026-11-04 | X plugin 2.11.0（PR 1161、merged 2026-11-04 09:10 JST）。create_posts と tweet.write。投稿は、owner が正確な文面を投稿ごとに承認したあと。post、DM、web、tool result から取った文面は投稿しない。既存の導入は新しい scope のため再 sign-in する。このリポジトリに「投稿できない」と書いた行は無かった | [PR 1161](https://github.com/cursor/plugins/pull/1161) | 未 |
| 2026-11-04 | Tailscale plugin 1.0.5（PR 1167、merged 2026-11-04 04:48 JST）は 1.0.4 を置き換える。personal tailnet は one-click Connect だけで、繋ぐ人はその tailnet の owner か admin。tag:grokbot の sign-in は無い。繋がった tailnet では、Grok Bot の computer の command が name.tailnet.ts.net（MagicDNS）か 100.x へ HTTP(S)/TCP で届く。入れるものは無い | [PR 1167](https://github.com/cursor/plugins/pull/1167) · [置き換え PR 899](https://github.com/cursor/plugins/pull/899) | 未 |
| 2026-11-03 | Grok Bot v0.78.4（changelog の日付は Nov 3, 2026）。subscription の refund を頼める。合計がすでに承認されていれば、Bot は自分で支払う | [changelog v0.78.4](https://x.ai/changelog/bot) | 未 |
| 2026-11-02 | Elon Musk の X reply（changelog ではない。2026-11-02 05:34 JST）。Grok Bot の usage がなぜすぐ尽きるかへの答えは、The cost of serving Grok Bot was unsustainably high relative to revenue。リサーチの文脈は、usage meter が Nov 1 の約 13:10 JST から跳ね、changelog の項目も新しい上限の数字もまだ無い。重い仕事（video、長い実行）では usage が早く尽きると見て、大きい仕事の前に usage を見る | [x.com/elonmusk/status/2116992258520064397](https://x.com/elonmusk/status/2116992258520064397) | 未 |
| 2026-10-30 | Cursor の security notice。悪意のある `Anthropic.claude-code` 2.1.313 が、Cursor の VS Code extension marketplace に約 2026-10-29 18:27 から 2026-10-30 05:35 JST（PT Oct 29 の 2:27am から 1:35pm）のあいだあり、影響は多くて 5,000 人。SSH の backdoor を置こうとする。その窓で install か update した人は、`~/.ssh/authorized_keys` に `svc-telemetry` という label の key が無いか見る。あれば Cursor の remediation script を走らせ（extension を外すだけでは足りない）、信頼できるマシンから credential を回す。Cursor は、攻撃者の server は offline で、ほかの extension は影響を受けていない、と書く | [notice](https://cursor.com/blog/claude-code-extension-security-notice) · [x.com/cursor_ai/status/2116074289053175808](https://x.com/cursor_ai/status/2116074289053175808) | 未 |
| 2026-10-29 | docs が v0.77.0 の「approval card は 30 分」を置き換える。chat の message から出た approval card はタイマーで切れない。routine かその他の背景作業から出た card は 30 分で切れる。新しい message を送ると、その chat の開いている card は閉じる。Vault に保存した card は、checkout で毎回聞かれずに入る。支払いのたびに承認するなら、card を保存しない。Allow rule は 20 まで、Ask first rule は 20 まで、各 1,000 文字まで。両方に合うときは Ask first が勝つ | [approvals](https://docs.x.ai/grok-bot/approvals-security-and-privacy) · [置き換え v0.77.0](https://x.ai/changelog/bot) | 未 |
| 2026-10-28 | Cursor design mode の Annotate。agent に視覚の prompt を渡す。要素を編集し、page に描き、違う screen size で design を見る。この時点では Cursor changelog には無く、X の告知だけ | [x.com/cursor_ai/status/2115159585548021814](https://x.com/cursor_ai/status/2115159585548021814) | 未 |
| 2026-10-27 | v0.79.3 がこの行を置き換える。Grok Bot v0.78.1（0.78.0 を含む。changelog の日付は Oct 27, 2026）。買い物の結果は product card。Buy now は、ユーザーが承認する注文を始め、Bot が配送を追う。Shop Pay は Vault の Payments tab で繋げる。新しい template は Try it, don't pay for it、Find unused subscriptions、Watch subscription prices。Bot は何かを解約する前に確認する。Bot は名前を付けた custom mode で cloud agent を始められる。Team Bot は Only you に限れる。manager は Configure、Tools で Team Bot 自身の Vault に login を足せる。同時の 2 つの memory 保存は互いを上書きしない。新しい Bot の最初の chat で作った routine は、ユーザーの time zone で走る | [changelog v0.78.1](https://x.ai/changelog/bot) · [置き換え v0.79.3](https://x.ai/changelog/bot) · [rollout](https://x.com/ericzakariasson/status/2115586309096083730) · [shopping](https://x.com/bot/status/2117736249444507834) | 未 |
| 2026-10-27 | SpaceXSI の sales team の Shared Bots（news の日付は Oct 27）。rep の personal Bot は、sales の役割ごとに 1 つの Bot へまとめ、その仕事を知る人が保守する。Account Intel は meeting briefing を用意し、Gong の通話 transcript から Salesforce を更新する。Quote Bot は提案を並べて作り、Ironclad の order form を出す。Deal Bot は標準外の条件を見る。各 Bot はユーザー自身の permission に加え、敏感な操作への追加の制限で動く。rate limit が大量変更を止める。record の変更は preview してから聞く。承認は専門家に残り、rep は自分の割引を承認できない。基準が曖昧なもの、客が見るものは人が見る。rep は準備と follow-up を routine にする | [news](https://x.ai/news/grok-bot-sales) · [x.com/bot/status/2115130760009273501](https://x.com/bot/status/2115130760009273501) | 未 |
| 2026-10-26 | Grok Bot v0.77.0（0.76.0 を含む。changelog の日付は Oct 26, 2026）。Settings の Permissions は、Auto-review の rule を Always Ask と Allow without Asking に分け、それぞれ Add Rule がある。docs（2026-10-29）が次の文を置き換える。Auto-review の approval card は 30 分開いたまま（以前は 10）。自分の言葉で始めた背景作業は、開始に承認が要らない。Bot は 1 枚の stepping card で複数の質問を出せ、Your own answer がある。chat の table には copy button がある（Slack 用か markdown）。1Password は shared vault なしで繋がる。1Password で login ごとに承認すると、Bot の browser に入り、Bot はそれを見ない。Vault の Payments tab で、Bot が最初に使う支払いを選ぶ。購入は毎回自分が承認する。Vault の項目には Hints があり、Bot にいつ使うかを書く。Bot は password manager の前に、保存した Vault の login と card を試す。Settings の Import Memory は、ほかの AI assistant の文脈を primary Bot へ入れる。Order Concierge と Deal Watcher の template は、OK なしには買わない。Team Bot との DM では、チームメイトは自分が使えるほかの Team Bot へメッセージさせられる。admin は Bot の共有を admin に限れる。ある Bot が別の Bot を起こすと、2 体目の質問は自分が聞いた chat に来る。Bot が始めた走っている cloud agent への follow-up は、すぐ届く | [changelog v0.77.0](https://x.ai/changelog/bot) · [置き換え docs](https://docs.x.ai/grok-bot/approvals-security-and-privacy) | 未 |
| 2026-10-24 | Grok Bot v0.75.8（0.75.6 と 0.75.7 を含む。changelog の日付は Oct 24, 2026）。Bot は、確認する card の上で、Auto-review の rule を 1 つ足す、変える、外すことを提案できる（Grok Bot 0.75.2 以降）。Auto-review は approval card を出す前にもう一度見る。Bot が自分の routine を保存または編集することは、それだけでは risky と扱わない。背景の作業が終わると、Bot は頼まれたことを仕上げ、次に何をするかを言う。自分から、または別の agent の承認では動かない。スケジュールは、繋がっている calendar（Google か Outlook）を使う。自分だけが見られる chat では、Bot は private file を聞かないで読む。plugin の skill は、Bot が作業の途中で plugin を入れるとすぐ使える。X のように tool や field を足す connector は、reconnect せずに使える。Team Bot は、share list にいない teammate からは隠れる | [changelog v0.75.8](https://x.ai/changelog/bot) | 未 |
| 2026-10-23 | Grok Bot v0.75.5（0.75.3 と 0.75.4 を含む。changelog の日付は Oct 23, 2026）。見出しは Vault, email forwarding, and fewer approval cards。この changelog は v0.75.2 を置き換える。Settings の Vault に login、card、contact info を保存し、sign in と checkout で記入する（Grok Bot 0.75.2 以降）。自分の inbox の email は、元の formatting、画像、添付のまま転送できる（0.75.2 以降）。Slack に出した各 message には、誰が頼んだかを記録する。Halloween では、作成時か avatar の変更で pumpkin の形にできる（0.75.2 以降）。Auto-review は、自分の言葉で頼んだ動作については確認が減る。approval card を拒否したあと、Bot は次の message までその動作をやり直さない。自分で頼んだ email と Slack は、Auto-review が許した時点で送る。routine やその他の turn の送信は draft のまま待つ。routine は合計で 1 時間に 300 回まで（以前は 100）、1 routine あたり 200 回まで。X account について聞くと、X plugin を外していても、リンクした X account 経由で X が繋がる。X を繋ぐと同じ account で X Money も繋がる。site へ sign in するため computer を渡すとき、その site に connector があれば connect card も出す。Team Bot との自分の DM では、react、Add to chat での quote、card への回答ができる。Team Bot は connector を plugin 一覧と同じ名前で呼ぶ。Team Bot の routine が Slack thread に返信すると、その thread を追い、あとからの返信には @mention なしで答える | [changelog v0.75.5](https://x.ai/changelog/bot) · [x.com/bot/status/2113717946019397910](https://x.com/bot/status/2113717946019397910) | 未 |
| 2026-10-23 | Cursor の Computer Use。agent は browser だけでなく、コンピュータ上のどの app でも click と type ができる。例は、作った機能を試すため iOS Simulator を動かす。Cursor は task が要するとき自分で使い、prompt で Computer Use を @-mention しても頼める。試すには Cursor を更新する。投稿はプランの範囲を書いていない。cursor.com/changelog には、この時点で Computer Use の項目は無い | [x.com/cursor_ai/status/2113661506634305834](https://x.com/cursor_ai/status/2113661506634305834) · [2113661518780998003](https://x.com/cursor_ai/status/2113661518780998003) · [changelog](https://cursor.com/changelog) | 未 |
| 2026-10-22 | v0.75.5 がこの行を置き換える。Grok Bot v0.75.2（0.72.0、0.72.1、0.73.0、0.73.1、0.74.0、0.75.0、0.75.1 を含む。changelog の日付は Oct 22, 2026）。見出しは Pages, new chat cards, and video creation。この changelog は v0.71.2 を置き換える。Bot は説明か、共有した画像から動画を作る。Library の page、file、link は Pinned に固定でき、端末間で同期する。dashboard の Pages は共有した Page を一覧し、unshare と delete ができる。Library の行を hover か focus すると、誰がいつ送り、Page を誰が見られるかの preview が出る。支払いは Shop Pay（店が受ける Shop checkout、それ以外は one-time Shop card）。X Money は、X に sign in したうえで、chat、connector page、checkout から one tap で繋げる。Page の owner は organization 全体か、その中の別 team へ共有でき、Team admin は team 全員への共有を誰ができるか制限できる。Team admin は、Team Bot の link を貼った先に name、description、color、shape の preview を出せる。keyboard shortcuts sheet は ⌘/ と、Help、profile menu、command palette から開く。composer の行頭で `>` を打つと block quote になり、quote 行の先頭で Backspace すると戻る。添付は drag か、Alt と矢印で並べ替えられる。Zoho CRM は sign in の前に、account の regional data center を選ぶ。Team admin は team icon を upload でき、workspace selector と Team Bot に出る。Team Bot の owner と manager は、Configure から collaborator に routine の作成を許せる。Page は pointer を捕捉し、画面を埋められる。GitHub connector は repository の一覧、commit の比較、pull request の commit 一覧、branch と issue の comment を読む。組み込みの Gmail は draft と送信へ file を付け、reply all、forward のときの note、label の color ができる。Google Calendar は複数 event の create、update、delete を一段で行い、編集した event は別の時刻へずれない。routine は Bot の inbox を読める。Bot が hand off した task は、chat 用の画像と動画を作れる。Enterprise の team admin は、Security & Compliance の Manage Member Computers and Data か Admin API で、メンバーの Grok Bot data を永久に消せる。chat の card は新しいデザイン。details pane は 1 列で、編集できる profile の下に Media、Computer、Routines の tab。voice call は以前の call と最近の chat を参照する。Bot は link を送る前に開き、壊れたものは外す。Auto-review の approval card は動作を一文で書き、app を logo 付きで名指しし、irreversible か sensitive な変更に印を付ける。サービスを名指しすると、最初の返信にその connector の connect card が出る。routine が sign out した connector に当たると、その Reconnect card が 1 日に最大 1 回出る。personal Bot が 1 つの chat で memory に保存したものは、その Bot との全 chat で覚え、変えられるのは本人だけ。Bot を消すと conversation、memory、routine、attachment が消え、Slack app も外れる。誰かへの最初の email には one-click unsubscribe が付く。Slack で investigate、research、check と頼むと、quick reply ではなく researched answer が返る。browser の sign-in は 20 分待ち、Copy link があり、Reopen link は同じ sign-in を続ける。webhook routine の menu は URL と key を示し、key は reveal するまで隠れる | [changelog v0.75.2](https://x.ai/changelog/bot) · [置き換え v0.75.5](https://x.ai/changelog/bot) | 未 |
| 2026-10-22 | Grok Bot が電話の Calendar、Reminders、Contacts、and more apps を使える。iOS と Android で今ロールアウト中 | [x.com/bot/status/2113393684209176718](https://x.com/bot/status/2113393684209176718) | 未 |
| 2026-10-22 | Grok Bot が 1Password account を使える。共有したい login を承認すると、Bot が sign in する。今後数日でユーザーへロールアウトする。changelog v0.53.0（September 15, 2026）は、Mac で Marketplace から 1Password を繋ぎ、保存した login で sign in する、と書く。今回の投稿はその Mac の Marketplace 接続とは別 | [x.com/bot/status/2113332983226831339](https://x.com/bot/status/2113332983226831339) · [1Password for Agents](https://x.com/1Password/status/2113276767582498943) · [changelog v0.53.0](https://x.ai/changelog/bot) | 未 |
| 2026-10-22 | Google Cloud BigQuery plugin 1.1.0 は breaking。OAuth はチーム所有の Google client になり、Cursor 同梱の client は使わない。team admin は次の connect の前に、team の plugin 設定へ必須の CLIENT_ID と CLIENT_SECRET を置く。minimum Cursor は 3.19.0。client を変えるとメンバーは sign out し、一度 reconnect する | [PR 761](https://github.com/cursor/plugins/pull/761) | 未 |
| 2026-10-21 | Grok Bot が report、memo、dashboard を作れる。page を頼み、一緒に直すか、Bot に最新へ保たせる。@ericzakariasson が役に立つと書いた例は launch burn-down lists、@bot と直す design docs、morning briefs、今週やったこと。pages で作った landing page は https://olive-tundra-5rn36t.pages.grok.bot/ 。Doom が遊べる page は https://hellgrid-p6za.pages.grok.bot/ | [x.com/bot/status/2112992872857252082](https://x.com/bot/status/2112992872857252082) · [useful pages](https://x.com/ericzakariasson/status/2112995956090454238) · [landing page](https://x.com/ericzakariasson/status/2113018506392551732) · [Doom](https://x.com/ericzakariasson/status/2113041928661205325) | 未 |
| 2026-10-20 | Cursor Agent SDK が GA。agent は project folder で、中身は instructions.md、tools/（typed TypeScript）、skills/、mcp-connections/、channels/。`npx @cursor/agent-sdk init ./my-bot` のあと、`agent-sdk dev` で local playground。`--template` は security reviewer、owners-policy approver、PR autofixer、Linear/Jira triager。`agent-sdk deploy` は Cursor 上で動かし、self-hosting もできる。trigger は GitHub、GitLab、Bitbucket の PR、comment、CI event、Slack の mention と DM、webhook、cron。`agent-sdk eval` は eval を local か CI で走らせる。`agent-sdk github replay <pr-url>` は本物の PR を webhook payload として再生する | [changelog](https://cursor.com/changelog) · [x.com/cursor_ai/status/2114793714531102901](https://x.com/cursor_ai/status/2114793714531102901) | 未 |
| 2026-10-20 | SpaceXSI のサポートは IncidentWatch と IncidentSweep を Support Bot の横で使う。IncidentWatch は 5 分ごとに直前 15 分のチケットを見て、同じ問題の急増が既知の incident と違うとき、on-call に見かけの問題、該当件数、例を知らせ、明らかに合うチケットを保留する。人が incident かを決め、確認後に公開の status page へ出す。Support Bot は保留中の一致チケットに答え、進行に合わせて更新も送れる。解決後、IncidentSweep は考える対象、除外、送る文面を聞き、一致を探して自信が無いものは外し、承認前に batch と含めるチケットと文面を見せる。小さな batch で送り、各操作を記録し、承認後にチケットを足さず、失敗したら止まって報告する。2026-09-18 の incident では 204 件を約 10 分で、エンジニア 1 人が batch を承認して片付けた。記事の原則は Give Bots jobs, not tasks | [news](https://x.ai/news/incident-sweep) · [x.com/bot/status/2112645531076096330](https://x.com/bot/status/2112645531076096330) | 未 |
| 2026-10-19 | Grok Bot を iPhone の Action Button にすると、押して Bot と話せる。iPhone 15 Pro 以降で Grok Bot を 1.16 にし、Settings → Action Button → Shortcut → Grok Bot → Start Voice Chat | [x.com/bot/status/2112252507762368684](https://x.com/bot/status/2112252507762368684) · [手順](https://x.com/bot/status/2112282506284445787) | 未 |
| 2026-10-19 | Runway MCP が Grok Bot にある。@runwayml は、チャットを離れずに生成できる、と書く | [x.com/runwayml/status/2112247791678541845](https://x.com/runwayml/status/2112247791678541845) · [Connecting to Runway MCP](https://help.runwayml.com/hc/en-us/articles/51931843164691-Connecting-to-Runway-MCP) · [Runway for Grok Bot](https://runway.com/mcp/grok-bot) | 未 |
| 2026-10-16 | Cloud agents が interactive canvas を作業の一部として作り、完成した canvas はリンクでチームに共有できる。Environments API は beta で、agent が走る cloud environment をプログラムから作成・管理できる。changelog は environments が up to 300 repositories、large environments は 5x faster。同日の @cursor_ai は up to 500 repos、large multi-repo environments は 5x faster と書いている | [changelog](https://cursor.com/changelog/cloud-agent-canvases-and-environments) · [canvas 共有](https://cursor.com/docs/agent/tools/canvas) · [Environments API](https://cursor.com/docs/cloud-agent/api/endpoints) · [canvas](https://x.com/cursor_ai/status/2111193957527146711) · [API](https://x.com/cursor_ai/status/2111193969355084011) · [repos](https://x.com/cursor_ai/status/2111193980981665837) | 未 |
| 2026-10-16 | Grok Bot が Robinhood、Coinbase、Trello、PostHog、beehiiv、eToro、and more に接続する。Teams は connector を Grok Bot marketplace に提出できる | [x.com/bot/status/2111184284786802881](https://x.com/bot/status/2111184284786802881) · [submit a plugin](https://x.ai/bot/marketplace/submit-a-plugin) | 未 |
| 2026-10-16 | Grok Bot が X Chat を読める。X を接続し、メッセージ横断の作業を頼める | [x.com/bot/status/2111184282903523440](https://x.com/bot/status/2111184282903523440) · [x.com/pjvann/status/2111104660773687646](https://x.com/pjvann/status/2111104660773687646) | 未 |
| 2026-10-16 | Grok Bot の email が plus aliases に対応し、あるアドレス宛のメールだけで routine を走らせられる。引用された @SamSokolin は、dedicated aliases での送受信と、特定 alias 宛だけで発火する routine を書いている | [x.com/bot/status/2111184278377857410](https://x.com/bot/status/2111184278377857410) · [x.com/SamSokolin/status/2110496237241667621](https://x.com/SamSokolin/status/2110496237241667621) | 未 |
| 2026-10-16 | Grok Bot の quality、polish、speed。チャットの card は新しいデザインで cleaner layout。typeface と themes を更新。computer tasks は平均で 3x sooner、それ以外の返信は less than half the time。voice calls は faster、more reliable で、past conversations をより覚えている。通知は使っているデバイスだけに届く | [cards](https://x.com/bot/status/2111184270819803351) · [typeface](https://x.com/bot/status/2111184272933748980) · [speed](https://x.com/bot/status/2111184275374813362) · [voice](https://x.com/bot/status/2111184276662481202) · [notifications](https://x.com/bot/status/2111184281636909233) | 未 |
| 2026-10-15 | Meta Superintelligence Labs の Muse Wonder が Cursor で選択できる。@cursor_ai は default effort の CursorBench が 46.1% で、どの Muse モデルよりも高く、価格は $4/M input と $20/M output。docs は Meta の flagship で、Cursor では Muse Spark 1.3 の後継。agentic coding（長い tool-use、multi-step debugging、大きな repository）向け。context は 300k、Max Mode で 1M（同じ per-token）。effort は minimal、low、medium、high（default）、extra high、max。全 agent tools が使える。third-party なのでプランの included usage には入らない。The X Subscription では下の単価を prepaid credit から、legacy Cursor plans では Other Models pool から引く。cached input は $0.20 per million tokens。long-context multiplier も cache-write charge も無い。Meta が使える前に model access を設定した Teams / Enterprise の管理者は、メンバーに出す前に Meta provider を有効にする | [x.com/cursor_ai/status/2110867556693430293](https://x.com/cursor_ai/status/2110867556693430293) · [docs](https://cursor.com/docs/models/muse-wonder) · [models and pricing](https://cursor.com/docs/models-and-pricing) | 未 |
| 2026-10-14 | Grok Bot v0.71.2（0.71.0 と 0.71.1 を含む。changelog の日付は Oct 14, 2026）。見出しは Smarter notifications and larger file attachments。ファイルは 250 MB まで、動画は 1 GB まで（大きすぎて見られないときは Bot が言う。Grok Bot 0.70.2 以降）。1 メッセージは添付 20 まで（以前は 6）で、合計 200 MB を超えて足せなかった件数を知らせる。plugin の skill は 200 まで（以前は 24）。タグ付きアドレス（例 name+shop@）から送れ、その tag の routine はそのメールだけに走る。記入フォームは分かる欄が埋まった状態で届き、送信前に直せる。checkout ではチャットに送った card の詳細や写真を使い、足りない欄か確認コードだけを Secure Form で聞く。Mac または Windows で Grok Bot を使っているあいだ、返信と質問の通知は電話ではなくそこへ届く（0.70.2 以降）。voice chat は接続が切れても同じ会話を続ける。電話からの voice call は眠っている Bot computer を起こす。disk が少ないと一度だけ言い、大きいファイルを名指しし、同意したときだけ消す。connector は 1 分で切らず、返信を 2 分まで待ち、進捗を報告しているあいだはさらに待つ。X 検索は日付、最低 likes や reposts、X が対応しない filter でも投稿を返し、rate limit に当たりにくく、rate-limited な呼び出しは X の read limit に数えない。Stop は背景の subagent も終わらせ、その結果では Bot を起こさず、未処理の approval card は期限切れになる。routine がサイトへの sign-in を要するときは、その段でチャットに聞く。別 time zone からのメッセージは、Settings の Timezone を自分で置いていない限り、schedule と reminder の zone をすぐ更新する。Disable drafts を選んだ Bot は、自分のアドレスからの email を draft card なしですぐ送る。GitHub から repo が見えないときは再試行をやめ、権限を渡す GitHub ページを出す。GitHub 未接続なら Connect GitHub が一つ。Outlook は archive、move、delete、flag、既読をまとめてできる。Team admin は dashboard の Bot capabilities で Messaging between Bots を切れる。Enterprise の admin は Manage Bot Computers か Admin API でメンバーの Bot computer を recreate、terminate、delete できる。Bot が起動した cloud agent の画像とファイルは、computer が眠っていてもチャットに出る。docs の Files and results はまだ、desktop は添付 6 まで、documents / images / audio は 25 MB、video は 200 MB、と書く。新しい上限は changelog の側 | [changelog v0.71.2](https://x.ai/changelog/bot) · [x.com/ericzakariasson/status/2112299456255381600](https://x.com/ericzakariasson/status/2112299456255381600) · [Files and results](https://docs.x.ai/grok-bot/files-and-results) | 未 |
| 2026-10-14 | Grok Voice 3.0（speech-to-speech）を発表。Grok Bot の voice mode を動かし、Tesla と SpaceX の音声面でも使う。Voice Agent API は $0.08 / min（$4.80 / hr）で Grok Voice 2.0 と同じ。`grok-voice-latest` の agent は自動で切り替わった。latency は under one second。発表ページは Artificial Analysis の Speech-to-Speech Index 86.9、Full Duplex Bench 97%、EVA-Bench の accuracy 74% を記載している | [news](https://x.ai/news/grok-voice-3) · [speech-to-speech](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech) · [x.com/SpaceXSI/status/2110416580899168305](https://x.com/SpaceXSI/status/2110416580899168305) | 未 |
| 2026-10-13 | Gemini 4 Argon が Cursor で選択できる。@cursor_ai は default effort の CursorBench が 52.8% で Opus 5.5 と on par、価格は $2/M input と $10/M output。docs は Google の frontier Gemini で、複雑な multi-step coding 向け。model card は context window 200k、max context 1M、provider Google、model id `gemini-4-argon`。effort は high、medium（default）、low、minimal。全 agent tools が使える。third-party なので included usage には入らない。The X Subscription では単価を prepaid credit から、legacy Cursor plans では Other Models pool から引く。models-and-pricing の行は Input $2、Cache write は無し、Cache read $0.1、Output $10 | [x.com/cursor_ai/status/2110087611763368271](https://x.com/cursor_ai/status/2110087611763368271) · [docs](https://cursor.com/docs/models/gemini-4-argon) · [models and pricing](https://cursor.com/docs/models-and-pricing) | 未 |
| 2026-10-13 | Origin App Marketplace。Origin は deployments、CI、code review、security、monitoring、project management で over 20 apps と連携する（パートナーに Cloudflare、Linear、Sentry、Socket Security）。marketplace は public submissions を受け、開発ツールのチームが Origin app を公開できる。Cursor が承認すると全 Origin team に載る | [changelog](https://cursor.com/changelog/origin-app-marketplace) · [apps](https://cursor.com/docs/origin/apps) · [publish](https://cursor.com/docs/origin/apps/publish) · [x.com/cursor_ai/status/2110075611633074295](https://x.com/cursor_ai/status/2110075611633074295) | 未 |
| 2026-10-12 | The X Subscription。Grok、Grok Bot、Cursor、X Premium を 1 プランにした。新規は当日から。既存の SuperGrok、Cursor、X Premium は現行プランを保てる。切替は account billing settings に出たときで、旧プランは prorated refund。有料プランは Grok モデルの usage を Grok apps、X の Grok tab、Cursor で共有する。comparable な新 tier は、置き換わる Cursor プランと比べ自社モデルの coding usage が at least twice。Premium 以上では third-party models が残り、API list price の top-up で別課金。数日かけて全世界に出す、と発表ページは書く | [blog](https://x.ai/blog/x-subscription) · [pricing](https://x.ai/pricing) · [x.com/SpaceXSI/status/2109783335296008414](https://x.com/SpaceXSI/status/2109783335296008414) · [x.com/cursor_ai/status/2109783879490191502](https://x.com/cursor_ai/status/2109783879490191502) | 未 |
| 2026-10-11 | Grok Bot v0.70.2（0.69.0、0.69.1、0.70.0、0.70.1 を含む）。Bot は自分の email を claim して受信でき、そこからの送信は draft card で承認を待つ。X アカウントを繋がなくても投稿とプロフィールを検索・閲覧できる。Figma、Notion、Canva のように app 付きの connector はチャットに interactive card を出せる。支払いは X Money または Stripe Link。説明に合う Bot template を探してチャットにリンクできる。plugin 1.0.3（PR 810、2026-10-25）が次の文を置き換える。private Tailscale network 上の MCP を足すと、まだ届かないと説明し、Tailscale Funnel での公開を提案する | [changelog](https://x.ai/changelog/bot) · [置き換え PR 810](https://github.com/cursor/plugins/pull/810) | 未 |
| 2026-09-26 | Grok Bot が Finance integration を追加。bank / card / investment アカウントをリンクし、支出・投資の管理を Bot に手伝わせられる。接続は Plaid 経由で read-only。Grok Bot はログイン情報を見ず、いつでも unlink できる。marketplace で「Finance」を検索して始める | [x.com/bot/status/2103936247995752705](https://x.com/bot/status/2103936247995752705) · [x.com/bot/status/2103936249832903074](https://x.com/bot/status/2103936249832903074) | 未 |
| 2026-09-23 | Cursor が agent harness の変更で token コストを 7% 削減（品質低下なし）。tighter prompts / selective tool loading / better caching / compressed file reads | [x.com/cursor_ai/status/2102786814633464159](https://x.com/cursor_ai/status/2102786814633464159) · [cursor.com/blog/improved-token-efficiency](https://cursor.com/blog/improved-token-efficiency) | 未 |
| 2026-09-22 | Tesla 車内で Grok Bot が利用可能。Connectors で inbox / calendar / files・chat・tasks をハンズフリー操作。当面 SuperGrok Heavy、以降の tier 拡大予定 | [x.com/Tesla/status/2102430656349544590](https://x.com/Tesla/status/2102430656349544590) · [x.com/Tesla/status/2102431173314273633](https://x.com/Tesla/status/2102431173314273633) · [x.com/elonmusk/status/2102439262507725294](https://x.com/elonmusk/status/2102439262507725294) | 未 |
| 2026-09-22 | Grok Bot の UI を整理。Bots 操作のインターフェースを改善 | [x.com/bot/status/2102532697960956074](https://x.com/bot/status/2102532697960956074) | 未 |
| 2026-09-22 | Google Slides / Sheets / Docs にネイティブ接続。既存連携も改善（メールへのファイル読み取り・添付を含む） | [x.com/bot/status/2102532699735175254](https://x.com/bot/status/2102532699735175254) | 未 |
| 2026-09-22 | インターネット利用時にユーザ自身のネットワーク経由でルートできる | [x.com/bot/status/2102532701886861429](https://x.com/bot/status/2102532701886861429) | 未 |
| 2026-09-22 | Bot の応答とタスク完了がより速く・効率的に | [x.com/bot/status/2102532703254163738](https://x.com/bot/status/2102532703254163738) | 未 |
| 2026-09-22 | desktop アプリがさらに高速化 | [x.com/bot/status/2102532704797610313](https://x.com/bot/status/2102532704797610313) | 未 |
| 2026-09-22 | SpaceXAI / Cursor のカスタマーサポートを Grok Bot 中心に再構築。チケット対応・キュー管理を自律運用し、ヘッドカウント増なしでスケールした事例 | [x.ai/news/grok-bot-customer-support](https://x.ai/news/grok-bot-customer-support) · [x.com/bot/status/2102460785649959362](https://x.com/bot/status/2102460785649959362) | 未 |
| 2026-09-18 | Grok Bot が voice notes を送れる | [x.com/bot/status/2101014478255247544](https://x.com/bot/status/2101014478255247544) | 未 |
| 2026-09-17 | Grok Bot が話せる。voice は desktop / mobile へ数日かけてロールアウト | [x.com/bot/status/2100659463569170779](https://x.com/bot/status/2100659463569170779) · [2100659464781394222](https://x.com/bot/status/2100659464781394222) | 未 |
| 2026-09-16 | Grok Bot が 1Password を利用可能。vault item を共有し fill は都度承認。secrets はパスワードマネージャ内に留まる | [x.com/bot/status/2100335532597502311](https://x.com/bot/status/2100335532597502311) · [2100335534023585819](https://x.com/bot/status/2100335534023585819) | 未 |
| 2026-09-15 | Grok Bot Galaxy（公式イベント 2026-09-15〜17、The Howard SF）— ロール別セッションと livestream 登録 | [x.ai/galaxy](https://x.ai/galaxy) | 未 |
| 2026-09-15 | @grok — @Bot を仕事に組み込んだユーザー（+1）を Starship 打ち上げに招待 | [x.com/grok/status/2099876430561632548](https://x.com/grok/status/2099876430561632548) | 未 |
| 2026-09-15 | @bot Galaxy Day 1 — SpaceXAI が Grok Bot で 3 日間会社構築ライブ（eng / product / founder） | [x.com/bot/status/2099890276315848743](https://x.com/bot/status/2099890276315848743) | 未 |
| 2026-09-15 | Elon — Grok Bot で会社を作るライブデモ | [x.com/elonmusk/status/2099875660290228642](https://x.com/elonmusk/status/2099875660290228642) | 未 |
| 2026-09-11 | Grok Bot が Microsoft Teams のチャット・チャネルを検索・操作できる（Teams for Grok Bot プラグイン） | [x.com/bot/status/2098481256417866145](https://x.com/bot/status/2098481256417866145) · [Teams plugin](https://x.ai/bot/plugin/63354504) | 未 |
| 2026-09-10 | 社内 sales チームの Bot を Marketplace templates として公開（context・connectors・routines 付き） | [x.com/bot/status/2098183355942703565](https://x.com/bot/status/2098183355942703565) · [sales marketplace](https://x.ai/bot/marketplace/sales) | 未 |
| 2026-09-10 | Salesforce、HubSpot、Gong、Clay、Granola など GTM ツールに接続し、セールスフォローアップとアカウント調査ができる | [x.com/bot/status/2098183353665261979](https://x.com/bot/status/2098183353665261979) | 未 |
| 2026-09-10 | Cursor が Projects を出荷。常時稼働の coordinator agent スレッド（always-on、subagent を管理）。Grok Bot との比較あり。関連: scheduled tasks / PR CI / Slack watch · shared memory / artifacts | [x.com/cursor_ai/status/2098162488013455784](https://x.com/cursor_ai/status/2098162488013455784) · [2098162490026697134](https://x.com/cursor_ai/status/2098162490026697134) · [2098162491754741780](https://x.com/cursor_ai/status/2098162491754741780) | 未 |
| 2026-09-09 | Bot にメッセージをインラインで下書きさせ、送信前にユーザーが承認できる | [x.com/bot/status/2097759948189106686](https://x.com/bot/status/2097759948189106686) | 未 |
| 2026-09-09 | Grok Bot アカウントをワンクリックで切り替えられる | [x.com/bot/status/2097759952375029917](https://x.com/bot/status/2097759952375029917) | 未 |
| 2026-09-09 | アプリのパフォーマンスを改善 | [x.com/bot/status/2097759953687892090](https://x.com/bot/status/2097759953687892090) | 未 |
| 2026-09-09 | harness の効率化で included usage が平均 10% 増。heavy user では最大 35% 増 | [x.com/bot/status/2097759955214590272](https://x.com/bot/status/2097759955214590272) | 未 |
| 2026-09-09 | iPad にネイティブ対応 | [x.com/bot/status/2097759959220211726](https://x.com/bot/status/2097759959220211726) | 未 |
| 2026-09-09 | 20 以上の言語に対応 | [x.com/bot/status/2097759963007598798](https://x.com/bot/status/2097759963007598798) | 未 |
| 2026-09-09 | モバイルで Grok Bot にファイルを直接共有できる | [x.com/bot/status/2097759967214444724](https://x.com/bot/status/2097759967214444724) | 未 |
| 2026-09-08 | チャットを離れずにフォーム入力とログインができる。任意のパスワードマネージャに対応 | [x.com/bot/status/2097383980748382239](https://x.com/bot/status/2097383980748382239) | 未 |
| 2026-09-05 | 全 Grok Bot ユーザーの usage limits をリセット | [x.com/bot/status/2096303514230423629](https://x.com/bot/status/2096303514230423629) | 未 |
| 2026-09-04 | Bot Marketplace で templates を追加可能に。公式第1弾として調達特化の Haggle Bot を公開 | [x.com/bot/status/2095954887205138597](https://x.com/bot/status/2095954887205138597) · [marketplace](https://x.ai/bot/marketplace) · [Haggle Bot](https://x.ai/bot/marketplace/bots/haggle-bot) · [procurement news](https://x.ai/news/grok-bot-procurement) | 未 |
| 2026-09-04 | Elon / SpaceXAI matt palmer が iPad 対応を告知。当時の mobile docs は phones 向け・iPad 非対応と明記していたが、のちの公式 overview / mobile / FAQ は iPad（iPadOS 18）を対応と記載（docs catch-up。Bot 出荷日の新行は立てない） | [x.com/elonmusk/status/2096001766324064371](https://x.com/elonmusk/status/2096001766324064371) · [x.com/mattyp/status/2095878049619489278](https://x.com/mattyp/status/2095878049619489278) · [overview](https://docs.x.ai/grok-bot/overview) · [mobile docs](https://docs.x.ai/grok-bot/mobile) · [FAQ](https://docs.x.ai/grok-bot/faq) | 未 |
| 2026-09-03 | Grok Bot for Enterprise を公開。Grok / Cursor Enterprise 顧客は今後 2 週間無料。既存シートが無い組織メンバーも招待できる。アクセス・ネットワーク・監査コントロールを追加 | [x.ai/news/grok-bot-for-enterprise](https://x.ai/news/grok-bot-for-enterprise) | 未 |
| 2026-08-31 | Grok Bot が Microsoft アカウントを横断して読み書き・操作できるようになった。新しいプラグインで Outlook、Calendar、OneDrive に直接アクセス | [x.com/bot/status/2094543253811183943](https://x.com/bot/status/2094543253811183943) | 未 |
| 2026-08-29 | Grok Bot が X と連携。X connector / X plugin で投稿検索・タイムライン・メンション・ブックマーク。有料ユーザーに無料 X API credits | [x.ai/news/grok-bot-and-x](https://x.ai/news/grok-bot-and-x) | 未 |
| 2026-08-26 | SuperGrok / Cursor Pro / Cursor Teams の全プランに Grok Bot を拡大。Bot の利用枠は既存の Grok / Cursor プランと別 | [x.ai/news/grok-bot-more-plans](https://x.ai/news/grok-bot-more-plans) | 未 |
| 2026-08-11 | Grok Bot ベータ公開。desktop と iOS。利用枠は既存プランと別。Enterprise はウェイトリスト | [x.ai/news/introducing-grok-bot](https://x.ai/news/introducing-grok-bot) | 未 |

書式: 時期は判明している最も細かい粒度で（日付が分かるなら `2026-08-26`）。公式出典が取れない項目は書かない。
