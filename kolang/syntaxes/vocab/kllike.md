# kllike（グリーンランド語（カラーリット語））の語彙

- 言語: グリーンランド語（カラーリット語）　文字: ラテン文字（æ ø å を使う）　FineWeb2 の資源量の段階: 低
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: なし（enlike と同じ。assign は target_first、append は value_first、funcapp は func_first）
- 注意: 【重要】グリーンランド語のプログラミング用語は確認できなかった。グリーンランド語は多総合語（語幹に接尾辞を重ねて文を作る）で、`if` や `repeat` に当たる独立した語がない。そこで、グリーンランドの第二言語であるデンマーク語の命令法・名詞を仮置きした。すべて自信「低」。話者または辞書で、グリーンランド語の語に置き換える必要がある。語順も、実際のグリーンランド語の文法（接尾辞で動詞が決まる）には合わせていない。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | bemærk: | デンマーク語 bemærk「注意せよ」 | 低 | デンマーク語。グリーンランド語の語ではない |
| set | sæt | デンマーク語 sætte「置く」の命令法 | 低 | デンマーク語 |
| to（set x to 1） | til | デンマーク語 til「〜へ」 | 低 | デンマーク語 |
| append | tilføj | デンマーク語 tilføje「加える」の命令法 | 低 | デンマーク語 |
| to（append 1 to xs） | til | デンマーク語 til | 低 | デンマーク語 |
| increase | øg | デンマーク語 øge「増やす」の命令法 | 低 | デンマーク語 |
| decrease | formindsk | デンマーク語 formindske「減らす」の命令法 | 低 | デンマーク語 |
| if | hvis | デンマーク語 hvis「もし」 | 低 | デンマーク語。グリーンランド語では条件法の接尾辞（-ppat 等）で表すと聞くが、独立した語は不明 |
| is equal to | er lig med | デンマーク語 | 低 | デンマーク語 |
| is not equal to | er ikke lig med | デンマーク語 | 低 | デンマーク語 |
| is less than | er mindre end | デンマーク語 | 低 | デンマーク語 |
| is greater than | er større end | デンマーク語 | 低 | デンマーク語 |
| is at most | er mindre end eller lig med | デンマーク語 | 低 | デンマーク語 |
| is at least | er større end eller lig med | デンマーク語 | 低 | デンマーク語 |
| else | ellers | デンマーク語 ellers「さもなくば」 | 低 | デンマーク語 |
| repeat | gentag | デンマーク語 gentage「繰り返す」の命令法 | 低 | デンマーク語 |
| times | gange | デンマーク語 gange「回」 | 低 | デンマーク語 |
| break | afbryd | デンマーク語 afbryde「中断する」の命令法 | 低 | デンマーク語 |
| define | definér | デンマーク語 definere「定義する」の命令法 | 低 | デンマーク語 |
| return | returnér | デンマーク語 returnere「返す」の命令法 | 低 | デンマーク語 |
| true | sand | デンマーク語 sand「真」 | 低 | デンマーク語 |
| false | falsk | デンマーク語 falsk「偽」 | 低 | デンマーク語 |
| none | intet | デンマーク語 intet「何も（ない）」 | 低 | デンマーク語 |
| print | udskriv | デンマーク語 udskrive「印刷する」の命令法 | 低 | デンマーク語 |
| absolute | absolut | デンマーク語 | 低 | デンマーク語 |
| boolean | boolsk | デンマーク語 | 低 | デンマーク語 |
| character | tegn | デンマーク語 tegn「文字・記号」 | 低 | デンマーク語 |
| float | kommatal | デンマーク語 kommatal「小数」 | 低 | デンマーク語 |
| integer | heltal | デンマーク語 heltal「整数」 | 低 | デンマーク語 |
| length | længde | デンマーク語 længde「長さ」 | 低 | デンマーク語 |
| list | liste | デンマーク語 liste | 低 | デンマーク語 |
| maximum | maksimum | デンマーク語 | 低 | デンマーク語 |
| minimum | minimum | デンマーク語 | 低 | デンマーク語 |
| ordinal | tegnkode | デンマーク語 tegnkode「文字コード」 | 低 | デンマーク語 |
| range | interval | デンマーク語 interval「区間」 | 低 | デンマーク語 |
| round | afrund | デンマーク語 afrunde「丸める」の命令法 | 低 | デンマーク語 |
| sorted | sorteret | デンマーク語 sorteret「並べ替えた」 | 低 | デンマーク語 |
| to_text | tekst | デンマーク語 tekst | 低 | デンマーク語 |
| sum | summen | デンマーク語 summen「合計」 | 低 | デンマーク語 |
| add | addér | デンマーク語 addere「足す」の命令法 | 低 | デンマーク語 |
| subtract | subtrahér | デンマーク語 subtrahere「引く」の命令法 | 低 | デンマーク語 |
| times_of | multiplicér | デンマーク語 multiplicere「掛ける」の命令法 | 低 | デンマーク語 |
| divide | dividér | デンマーク語 dividere「割る」の命令法 | 低 | デンマーク語 |
| modulo | modulo | デンマーク語（ラテン語由来） | 低 | デンマーク語 |
| power | potens | デンマーク語 potens「べき乗」 | 低 | デンマーク語 |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
