# trlike（トルコ語）の語彙

- 言語: トルコ語　文字: ラテン文字（ç ğ ı İ ö ş ü を使う）　FineWeb2 の資源量の段階: 中
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: 動詞を文末に置く SOV にした。enlike のオプションの範囲: assign は target_first（`x değişkenine 1 ata`）、append は target_first（`xs listesine 1 ekle`）、repeat は begin が空（`3 kez tekrarla:`）、def は begin が空（`f(a, b) fonksiyonunu tanımla:`）、return は begin が空（`x değerini döndür`）、inc / dec も begin が空（`x değişkenini artır`）。比較は begin が空で、`x değeri 3 değerinden küçükse` の形（sep と end に語）。funcapp は func_first のまま
- 注意: 母音調和で語尾が変わる格語尾（x'e / x'i / 3'ten など）は、変数名・式の末尾に付けると正しい形が決まらない。そこで語尾が変わらない名詞（değişken「変数」、liste「リスト」、değer「値」）に格語尾を付けた形にした（`x değişkenine` = 変数 x に、`3 değerinden` = 値 3 より）。自然な文より冗長になる。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | not: | not | 高 | コメントの印（: まで含む） |
| set | ata | atamak「割り当てる」の命令法 | 高 | 文末の動詞。assign は `x değişkenine 1 ata` |
| to（set x to 1） | değişkenine | değişken「変数」+ 与格 -e | 中 | 「変数 x に」。x'e と書くと母音調和（x'e / x'a）が名前の読みで変わるため、名詞に語尾を付けた形にした |
| append | ekle | eklemek「加える」の命令法 | 高 | 文末の動詞 |
| to（append 1 to xs） | listesine | liste「リスト」+ 3 人称所有 -si + 与格 -ne | 中 | 「リスト xs に」。xs listesine 1 ekle |
| increase | artır | artırmak「増やす」の命令法 | 高 | x değişkenini artır |
| decrease | azalt | azaltmak「減らす」の命令法 | 高 |  |
| if | eğer | — | 高 |  |
| is equal to | değerine eşitse | değer + 与格 / eşit「等しい」+ 条件 -se | 中 | 「（x の値が）3 の値に等しければ」 |
| is not equal to | değerine eşit değilse | — | 中 | 「…に等しくなければ」 |
| is less than | değerinden küçükse | değer + 奪格 -den / küçük「小さい」+ -se | 中 | 「…の値より小さければ」 |
| is greater than | değerinden büyükse | — | 中 |  |
| is at most | değerinden küçük veya eşitse | — | 中 | 「小さいか等しければ」 |
| is at least | değerinden büyük veya eşitse | — | 中 |  |
| else | aksi halde | — | 高 | 「さもなくば」 |
| repeat | tekrarla | tekrarlamak「繰り返す」の命令法 | 高 | 3 kez tekrarla: |
| times | kez | — | 高 | 「〜回」。kere / defa も可 |
| break | döngüden çık | döngü「ループ」+ 奪格 / çıkmak「出る」の命令法 | 中 | 「ループから出ろ」 |
| define | tanımla | tanımlamak「定義する」の命令法 | 高 |  |
| return | döndür | döndürmek「返す」の命令法 | 高 | x değerini döndür |
| true | doğru | — | 高 |  |
| false | yanlış | — | 高 |  |
| none | hiçbiri | — | 中 | 「何も（ない）」。Python の None の訳。yok / boş も候補 |
| print | yazdır | yazdırmak「印字する」の命令法 | 高 |  |
| absolute | mutlak | — | 高 | mutlak değer の略 |
| boolean | mantıksal | — | 中 | mantıksal değer「論理値」の略。boolean をそのまま使うことも多い |
| character | karakter | — | 高 |  |
| float | ondalık | — | 高 | ondalık sayı「小数」 |
| integer | tamsayı | — | 高 |  |
| length | uzunluk | — | 高 |  |
| list | liste | — | 高 |  |
| maximum | maksimum | — | 高 |  |
| minimum | minimum | — | 高 |  |
| ordinal | karakter_kodu | — | 中 | 「文字コード」。アンダースコアは ASCII の名前として使えるように入れた |
| range | aralık | — | 高 |  |
| round | yuvarla | yuvarlamak「丸める」の命令法 | 高 |  |
| sorted | sıralı | — | 高 |  |
| to_text | metin | — | 高 | dize も使われる |
| sum | toplam | — | 中 | 「合計」。変数名に使われやすい語だが、英語の名前とはぶつからない |
| add | topla | toplamak「足す」の命令法 | 高 |  |
| subtract | çıkar | çıkarmak「引く」の命令法 | 高 |  |
| times_of | çarp | çarpmak「掛ける」の命令法 | 高 |  |
| divide | böl | bölmek「割る」の命令法 | 高 |  |
| modulo | kalan | — | 高 | 「余り」 |
| power | kuvvet | — | 高 | us も可 |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |

文法語（enlike にはなく、この言語の語順・活用のために足した語）

| 役割 | 語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| acc | değişkenini | değişken + 対格 -i | 中 | inc / dec の「変数 x を」 |
| cmp_sep | değeri | değer + 3 人称所有 -i | 中 | 比較の「x の値」。x değeri 3 değerinden küçükse |
| func | fonksiyonunu | fonksiyon「関数」+ 対格 | 中 | 「関数 f を定義せよ」の「関数を」 |
| value | değerini | değer「値」+ 対格 | 中 | return の「x の値を返せ」 |
