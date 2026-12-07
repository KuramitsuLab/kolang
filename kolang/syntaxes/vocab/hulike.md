# hulike（ハンガリー語）の語彙

- 言語: ハンガリー語　文字: ラテン文字（á é í ó ö ő ú ü ű を使う）　FineWeb2 の資源量の段階: 中
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: assign は target_first（`legyen x értéke 1`）。append は target_first（`xs listához fűzd hozzá 1`）、inc / dec は `növeld x értékét`。funcapp は func_first のまま。enlike のオプションの範囲内
- 注意: ハンガリー語は格語尾が母音調和で変わる（1-re / 3-ra など）ので、変数名・式の末尾に語尾を付ける形は避け、語尾が決まった名詞（lista「リスト」→ listához、érték「値」→ értéke / értékét）に付けた。短い冠詞 a / az は予約語になり変数名 a と衝突するので使わない。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | megjegyzés: | megjegyzés「注」 | 高 | コメントの印（: まで含む） |
| set | legyen | lenni「ある」の命令法（接続法）3 人称 | 高 | 「x の値が 1 であれ」。数学の「x を 1 とする」にあたる定型 |
| to（set x to 1） | értéke | érték「値」+ 3 人称所有 -e | 高 | legyen x értéke 1 =「x の値は 1 であれ」 |
| append | fűzd hozzá | hozzáfűz「付け加える」の命令法（定活用） | 中 | `xs listához fűzd hozzá 1`。add hozzá / tedd hozzá も候補 |
| to（append 1 to xs） | listához | lista「リスト」+ -hoz（〜へ） | 中 | 「リスト xs へ」。母音調和で -hoz / -hez / -höz になるが、lista は後舌母音なので -hoz |
| increase | növeld | növel「増やす」の命令法（定活用） | 高 | növeld x értékét |
| decrease | csökkentsd | csökkent「減らす」の命令法（定活用） | 高 |  |
| if | ha | — | 高 |  |
| is equal to | egyenlő | — | 中 | 「x egyenlő 3」。正しくは 3-mal egyenlő だが、語尾が変わるので省いた |
| is not equal to | nem egyenlő | — | 中 |  |
| is less than | kisebb mint | — | 中 | 正しくは kisebb, mint 3（コンマ付き）。コンマは区切りと紛れるので省いた |
| is greater than | nagyobb mint | — | 中 | 同上 |
| is at most | legfeljebb | — | 高 | 「せいぜい」。ha x legfeljebb 3 |
| is at least | legalább | — | 高 | 「少なくとも」 |
| else | különben | — | 高 |  |
| repeat | ismételd | ismétel「繰り返す」の命令法（定活用） | 高 |  |
| times | alkalommal | alkalom「機会」+ -mal | 中 | 「〜回」。3 alkalommal。-szor は母音調和（3-szor / 5-ször / 10-szer）で変わるため使わない |
| break | lépj ki | kilép「出る」の命令法 | 中 | szakítsd meg も候補 |
| define | definiáld | definiál「定義する」の命令法（定活用） | 高 |  |
| return | adj vissza | visszaad「返す」の命令法 | 高 | add vissza（定活用）は英語の add と同じ綴りが予約語になり、関数名 add と衝突するため adj にした |
| true | igaz | — | 高 |  |
| false | hamis | — | 高 |  |
| none | semmi | — | 中 | 「何もない」。Python の None の訳 |
| print | kiír | kiírni「書き出す」 | 高 |  |
| absolute | abszolút | — | 高 |  |
| boolean | logikai | — | 高 | logikai érték「論理値」 |
| character | karakter | — | 高 |  |
| float | lebegőpontos | — | 高 |  |
| integer | egész | — | 高 |  |
| length | hossz | — | 高 |  |
| list | lista | — | 高 |  |
| maximum | maximum | — | 高 |  |
| minimum | minimum | — | 高 |  |
| ordinal | kód | — | 中 | 文字コード |
| range | tartomány | — | 高 |  |
| round | kerekít | — | 高 |  |
| sorted | rendezett | — | 高 |  |
| to_text | szöveg | — | 高 |  |
| sum | összeg | — | 高 |  |
| add | összead | — | 高 |  |
| subtract | kivon | — | 高 |  |
| times_of | szoroz | — | 高 |  |
| divide | oszt | — | 高 |  |
| modulo | maradék | — | 高 |  |
| power | hatvány | — | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |

文法語（enlike にはなく、この言語の語順・活用のために足した語）

| 役割 | 語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| inc_obj | értékét | érték + 3 人称所有 + 対格 -t | 中 | inc / dec の「x の値を」 |
