# qulike（ケチュア語（アヤクチョ方言、quy））の語彙

- 言語: ケチュア語（アヤクチョ方言、quy）　文字: ラテン文字（ñ を使う。アヤクチョの正書法）　FineWeb2 の資源量の段階: 極低
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: 動詞を文末に置く SOV にした。enlike のオプションの範囲: assign は value_first（`1-ta x-man churay`）、append は value_first（`1-ta xs-man yapay`）、inc / dec / return は begin が空（`x-ta wiñachiy`、`x-ta kutichiy`）、repeat は begin が空（`3 kuti kutipay:`）、比較は begin が空で sep が `-qa`（`x-qa 3-manta aswan uchuy kaptin`）、def は enlike と同じ前置（`rurana f(a, b):`）。funcapp は func_first のまま
- 注意: 【重要】私の知識は部分的で、文法（接尾辞 -ta「対格」、-man「〜へ」、-manta「〜より」、-wan「〜と」、-qa「主題」）と基本語彙の一部だけ確かだと思う。プログラミング用語は定訳がなく、ほとんどは語の意味からの推測（自信「低」）か、スペイン語からの借用（ケチュア語では借用が普通）である。接尾辞は名前や式の直後にハイフンで付ける（x-man）。話者または辞書で確認が要る。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | yuyay: | yuyay「思い出す・考え」 | 低 | 「メモ」にあたる語として yuyay を選んだ。定訳は確認できていない |
| set | churay | churay「置く」 | 中 | `1-ta x-man churay` =「1 を x に置け」。-y は不定形と命令形が同形 |
| to（set x to 1） | -ta | 対格 -ta | 中 | 目的語（値）に付く接尾辞。数や式の直後に付ける |
| append | yapay | yapay「加える」 | 中 | `1-ta xs-man yapay` =「1 を xs に加えよ」。yapa「おまけ」から |
| to（append 1 to xs） | -ta | 対格 -ta | 中 |  |
| increase | wiñachiy | wiñay「育つ」+ 使役 -chi | 低 | 「増やす」にあたる語として「育てさせる」を作った。定訳は不明 |
| decrease | pisiyachiy | pisi「少ない」+ -ya「〜になる」+ -chi（使役） | 低 | 「少なくならせる」の作語。定訳は不明 |
| if | sichus | sichus「もし」 | 中 | 条件を表す語。アヤクチョ方言で使われると記憶しているが、用法は確認が要る |
| is equal to | -wan kikin kaptin | -wan「〜と」/ kikin「同じ」/ kaptin「であるとき」 | 中 | 「3 と同じであるとき」 |
| is not equal to | -wan mana kikin kaptin | mana「〜でない」 | 中 |  |
| is less than | -manta aswan uchuy kaptin | -manta「〜より」/ aswan「より多く」/ uchuy「小さい」 | 中 | 「3 より小さいとき」 |
| is greater than | -manta aswan hatun kaptin | hatun「大きい」 | 中 |  |
| is at most | -manta aswan uchuy utaq kikin kaptin | utaq「または」 | 低 | 「小さいか同じ」。utaq の用法を確認していない |
| is at least | -manta aswan hatun utaq kikin kaptin | — | 低 | 同上 |
| else | mana chayqa | mana「でない」/ chayqa「それなら」 | 低 | 「そうでなければ」を直訳で組んだ |
| repeat | kutipay | kutipay「繰り返す」 | 中 |  |
| times | kuti | kuti「回・度」 | 中 | `3 kuti kutipay:` =「3 回繰り返せ」 |
| break | sayay | sayay「立つ・止まる」 | 中 | 「止まれ」。break の定訳は不明 |
| define | rurana | ruray「作る」+ -na（道具・手段） | 低 | 「作るためのもの」=関数の作語。定訳は不明 |
| return | kutichiy | kutichiy「返す・答える」 | 中 | `x-ta kutichiy` =「x を返せ」 |
| true | chiqaq | chiqaq「本当の」 | 中 | 綴りは方言で chiqaq / cheqaq |
| false | llulla | llulla「嘘」 | 中 |  |
| none | mana imapas | mana imapas「何も…ない」 | 中 | 「何もない」 |
| print | qillqay | qillqay「書く」 | 中 | print の定訳は不明。「書く」を使った |
| absolute | absoluto | スペイン語 absoluto | 低 | 借用。ケチュア語の語は不明 |
| boolean | booleano | スペイン語 booleano | 低 | 借用 |
| character | karakter | スペイン語 carácter（ケチュア語の綴りに寄せた） | 低 | 借用。ケチュア語の語は不明 |
| float | decimal | スペイン語 decimal | 低 | 借用 |
| integer | entero | スペイン語 entero | 低 | 借用 |
| length | sunin | suni「長い」+ 3 人称所有 -n | 低 | 「その長さ」の作語 |
| list | lista | スペイン語 lista | 中 | ケチュア語でも借用で使われると理解している |
| maximum | aswan_hatun | aswan「より」/ hatun「大きい」 | 低 | 「最も大きい」の作語。アンダースコアは ASCII の名前として入れた |
| minimum | aswan_uchuy | aswan / uchuy「小さい」 | 低 | 同上 |
| ordinal | kodigo | スペイン語 código（ケチュア語の綴りに寄せた） | 低 | 借用 |
| range | tupu | tupu「測る・尺度」 | 低 | range の定訳は不明。「尺度」から |
| round | muyuchiy | muyuy「回る・丸い」+ -chi | 低 | 「丸くさせる」の作語 |
| sorted | ñiqichasqa | ñiqichay「整える」+ -sqa（完了分詞） | 低 | 「整えられた」の作語 |
| to_text | qillqa | qillqa「書かれたもの」 | 低 | text の定訳は不明 |
| sum | llapan | llapan「すべて」 | 低 | 「全部」から。定訳は不明 |
| add | yapay | yapay「加える」 | 中 | append の終端語と同じ綴り |
| subtract | qichuy | qichuy「取り除く」 | 中 | 「引く」にあたる語として |
| times_of | mirachiy | miray「増える」+ -chi | 低 | 「増やさせる」の作語 |
| divide | rakiy | rakiy「分ける」 | 中 |  |
| modulo | puchu | puchu「残り」 | 中 |  |
| power | potencia | スペイン語 potencia | 低 | 借用 |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |

文法語（enlike にはなく、この言語の語順・活用のために足した語）

| 役割 | 語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| acc | -ta | 対格 -ta | 中 | inc / dec / return の「x を」 |
| loc | -man | -man「〜へ」 | 中 | assign / append の「x へ」 |
| topic | -qa | 主題 -qa | 低 | 比較の「x は」。条件文の主題標識として置いたが、用法は確認が要る |
