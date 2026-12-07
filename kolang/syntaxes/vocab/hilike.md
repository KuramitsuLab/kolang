# hilike（ヒンディー語）の語彙

- 言語: ヒンディー語　文字: デーヴァナーガリー文字　FineWeb2 の資源量の段階: 中
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: 動詞を文末に置く。enlike のオプションの範囲: assign は target_first で begin が空（`x में 1 रखो`）、append は target_first で begin が空（`xs के अंत में 1 जोड़ो`）、inc / dec は begin が空（`x बढ़ाओ`）、repeat は begin が空（`3 बार दोहराओ:`）、return は begin が空（`x लौटाओ`）。比較は begin も sep も空で、後置詞を end に置く（`x 3 से कम है`）。funcapp は func_first のまま
- 注意: ヒンディー語の後置詞（में / के / से）は独立した語なので、名前の直後に別の語として書ける（格語尾の母音調和がない）。word_segment は U+0900〜U+097F（母音記号・ヴィラーマ・ヌクタを含む）なので、デーヴァナーガリーの語どうしは空白で区切る。ヌクタ付きの字（ड़ ढ़ など）は NFC（ड + ़ の 2 コードポイント）で書いた。入力側の正規化が違うと別の文字列になるので注意。比較の sep が空なのは、ヒンディー語が「x 3 से कम है」のように 2 つの名詞を並べるため。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | टिप्पणी: | ṭippaṇī | 高 | コメントの印（: まで含む） |
| set | रखो | rakho（रखना「置く」の命令法） | 中 | `x में 1 रखो` =「x に 1 を置け」。定訳は確認できていない |
| to（set x to 1） | में | meṃ（〜の中に） | 高 |  |
| append | जोड़ो | joṛo（जोड़ना「加える」の命令法） | 高 |  |
| to（append 1 to xs） | के अंत में | ke ant meṃ（〜の末尾に） | 高 | `xs के अंत में 1 जोड़ो` |
| increase | बढ़ाओ | baṛhāo（बढ़ाना「増やす」の命令法） | 高 |  |
| decrease | घटाओ | ghaṭāo（घटाना「減らす」の命令法） | 高 |  |
| if | यदि | yadi | 高 | अगर も話し言葉で使う |
| is equal to | के बराबर है | ke barābar hai（〜に等しい） | 高 |  |
| is not equal to | के बराबर नहीं है | ke barābar nahīṃ hai | 高 |  |
| is less than | से कम है | se kam hai（〜より小さい） | 高 |  |
| is greater than | से अधिक है | se adhik hai（〜より大きい） | 高 | से ज़्यादा も話し言葉で使う |
| is at most | से कम या बराबर है | se kam yā barābar hai | 高 |  |
| is at least | से अधिक या बराबर है | se adhik yā barābar hai | 高 |  |
| else | अन्यथा | anyathā | 高 | नहीं तो も可 |
| repeat | दोहराओ | dohrāo（दोहराना「繰り返す」の命令法） | 高 |  |
| times | बार | bār「回」 | 高 |  |
| break | रुको | ruko（रुकना「止まる」の命令法） | 中 | 定訳は確認できていない。बाहर निकलो「出ろ」も候補 |
| define | फंक्शन | phaṅkśan（英語 function の借用） | 中 | 名詞を置いた。परिभाषित करो「定義せよ」は長いので避けた |
| return | लौटाओ | lauṭāo（लौटाना「返す」の命令法） | 高 |  |
| true | सत्य | satya | 高 |  |
| false | असत्य | asatya | 高 |  |
| none | कोई नहीं | koī nahīṃ「誰も・何も…ない」 | 中 | Python の None の訳。शून्य「ゼロ」も候補 |
| print | छापो | chāpo（छापना「印刷する」の命令法） | 中 | प्रिंट（借用）も使われる |
| absolute | निरपेक्ष | nirapekṣ「絶対的な」 | 中 |  |
| boolean | बूलियन | būliyan（借用） | 中 |  |
| character | अक्षर | akṣar「文字」 | 高 |  |
| float | दशमलव | daśamlav「小数」 | 中 |  |
| integer | पूर्णांक | pūrṇāṅk「整数」 | 高 |  |
| length | लंबाई | laṃbāī | 高 |  |
| list | सूची | sūcī | 高 |  |
| maximum | अधिकतम | adhiktam | 高 |  |
| minimum | न्यूनतम | nyūntam | 高 |  |
| ordinal | कोड | koḍ（英語 code の借用） | 中 |  |
| range | परास | parās「範囲（数学）」 | 中 | सीमा も候補 |
| round | गोल | gol「丸い」 | 中 | गोल करना「丸める」の略 |
| sorted | क्रमबद्ध | krambaddh | 高 |  |
| to_text | पाठ | pāṭh「テキスト」 | 中 | स्ट्रिंग（借用）も使われる |
| sum | योग | yog | 高 |  |
| add | जोड़ | joṛ | 高 |  |
| subtract | घटाव | ghaṭāv | 高 |  |
| times_of | गुणा | guṇā | 高 |  |
| divide | भाग | bhāg | 高 |  |
| modulo | शेषफल | śeṣphal | 高 |  |
| power | घात | ghāt | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
