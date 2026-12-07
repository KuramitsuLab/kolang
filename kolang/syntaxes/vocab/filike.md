# filike（フィンランド語）の語彙

- 言語: フィンランド語　文字: ラテン文字（ä ö å を使う）　FineWeb2 の資源量の段階: 中
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: append を value_first のまま（`lisää 1 listaan xs`）。assign は target_first（`aseta x arvoksi 1`）。funcapp は func_first。enlike と同じ
- 注意: 格語尾（-ksi / -an）は名詞に付けた（arvoksi「値として」、listaan「リストへ」）。変数名には付けない。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | huomautus: | huomautus「注」 | 高 | コメントの印（: まで含む） |
| set | aseta | asettaa「設定する」の命令法 | 高 |  |
| to（set x to 1） | arvoksi | arvo「値」+ 変格 -ksi | 高 | aseta x arvoksi 1 =「x を値 1 に設定せよ」 |
| append | lisää | lisätä「加える」の命令法 | 高 |  |
| to（append 1 to xs） | listaan | lista「リスト」+ 入格 -an | 高 | lisää 1 listaan xs =「1 をリスト xs に加えよ」 |
| increase | kasvata | kasvattaa「増やす」の命令法 | 高 |  |
| decrease | vähennä | vähentää「減らす」の命令法 | 高 |  |
| if | jos | — | 高 |  |
| is equal to | on yhtä suuri kuin | — | 高 | 「〜と同じ大きさだ」 |
| is not equal to | ei ole yhtä suuri kuin | — | 高 |  |
| is less than | on pienempi kuin | — | 高 |  |
| is greater than | on suurempi kuin | — | 高 |  |
| is at most | on enintään | — | 高 | 「せいぜい」 |
| is at least | on vähintään | — | 高 | 「少なくとも」 |
| else | muuten | — | 高 |  |
| repeat | toista | toistaa「繰り返す」の命令法 | 高 |  |
| times | kertaa | — | 高 | 3 kertaa =「3 回」 |
| break | keskeytä | keskeyttää「中断する」の命令法 | 高 | poistu silmukasta も可 |
| define | määrittele | määritellä「定義する」の命令法 | 高 |  |
| return | palauta | palauttaa「返す」の命令法 | 高 |  |
| true | tosi | — | 高 |  |
| false | epätosi | — | 高 |  |
| none | tyhjä | — | 中 | 「空」。Python の None の訳。ei mitään も候補 |
| print | tulosta | tulostaa「印刷する」の命令法 | 高 |  |
| absolute | itseisarvo | — | 高 |  |
| boolean | totuusarvo | — | 高 |  |
| character | merkki | — | 高 |  |
| float | desimaaliluku | — | 高 |  |
| integer | kokonaisluku | — | 高 |  |
| length | pituus | — | 高 |  |
| list | lista | — | 高 |  |
| maximum | suurin | — | 高 | 「最大のもの」 |
| minimum | pienin | — | 高 |  |
| ordinal | koodi | — | 中 | 文字コード |
| range | väli | — | 中 | 「区間」。vaihteluväli も使われる |
| round | pyöristä | pyöristää「丸める」の命令法 | 高 |  |
| sorted | järjestetty | — | 高 |  |
| to_text | teksti | — | 高 | merkkijono も定訳 |
| sum | summa | — | 高 |  |
| add | yhteenlasku | — | 高 |  |
| subtract | vähennyslasku | — | 高 |  |
| times_of | kertolasku | — | 高 |  |
| divide | jakolasku | — | 高 |  |
| modulo | jakojäännös | — | 高 |  |
| power | potenssi | — | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
