# etlike（エストニア語）の語彙

- 言語: エストニア語　文字: ラテン文字（ä ö õ ü š ž を使う）　FineWeb2 の資源量の段階: 中
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: なし（enlike と同じ。assign は target_first、append は value_first、funcapp は func_first）
- 注意: 格語尾（-ks / -sse）は名詞に付けた（väärtuseks「値として」、loendisse「リストへ」）。比較の「等しい」は語尾が変わる võrdne … -ga を避けて on sama mis にした。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | märkus: | märkus「注」 | 高 | コメントの印（: まで含む） |
| set | määra | määrama「定める」の命令法 | 高 |  |
| to（set x to 1） | väärtuseks | väärtus「値」+ 変格 -ks | 高 | määra x väärtuseks 1 =「x を値 1 に定めよ」 |
| append | lisa | lisama「加える」の命令法 | 高 |  |
| to（append 1 to xs） | loendisse | loend「リスト」+ 入格 -sse | 中 | 「リストへ」。loend は「一覧・リスト」の訳。järjend / nimekiri も使われる |
| increase | suurenda | suurendama「増やす」の命令法 | 高 |  |
| decrease | vähenda | vähendama「減らす」の命令法 | 高 |  |
| if | kui | — | 高 |  |
| is equal to | on sama mis | — | 中 | 「〜と同じだ」。正式な võrdne は共格 -ga が必要（3-ga）で、語尾が変わるため避けた |
| is not equal to | ei ole sama mis | — | 中 |  |
| is less than | on väiksem kui | — | 高 |  |
| is greater than | on suurem kui | — | 高 |  |
| is at most | on väiksem või võrdne kui | — | 中 | võrdne を使うが、後ろに kui を付ける形。不自然かもしれない |
| is at least | on suurem või võrdne kui | — | 中 | 同上 |
| else | muidu | — | 高 |  |
| repeat | korda | kordama「繰り返す」の命令法 | 高 | korda 3 korda: =「3 回繰り返せ」 |
| times | korda | — | 高 | korda「〜回」（repeat と同じ綴り） |
| break | katkesta | katkestama「中断する」の命令法 | 高 |  |
| define | defineeri | defineerima「定義する」の命令法 | 高 |  |
| return | tagasta | tagastama「返す」の命令法 | 高 |  |
| true | tõene | — | 高 |  |
| false | väär | — | 高 |  |
| none | tühi | — | 中 | 「空」。Python の None の訳 |
| print | trüki | trükkima「印刷する」の命令法 | 高 |  |
| absolute | absoluutväärtus | — | 高 |  |
| boolean | tõeväärtus | — | 高 |  |
| character | märk | — | 高 |  |
| float | ujukomaarv | — | 高 |  |
| integer | täisarv | — | 高 |  |
| length | pikkus | — | 高 |  |
| list | loend | — | 中 |  |
| maximum | suurim | — | 高 |  |
| minimum | vähim | — | 高 |  |
| ordinal | märgikood | — | 中 | 文字コード |
| range | vahemik | — | 高 |  |
| round | ümarda | ümardama「丸める」の命令法 | 高 |  |
| sorted | sorditud | — | 高 | järjestatud も可 |
| to_text | tekst | — | 高 |  |
| sum | summa | — | 高 |  |
| add | liida | liitma「足す」の命令法 | 高 |  |
| subtract | lahuta | lahutama「引く」の命令法 | 高 |  |
| times_of | korruta | korrutama「掛ける」の命令法 | 高 |  |
| divide | jaga | jagama「割る」の命令法 | 高 |  |
| modulo | jääk | — | 高 |  |
| power | astenda | astendama「べき乗する」の命令法 | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
