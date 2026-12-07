# bnlike（ベンガル語）の語彙

- 言語: ベンガル語　文字: ベンガル文字　FineWeb2 の資源量の段階: 中
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: 動詞を文末に置く。enlike のオプションの範囲: assign は target_first（`ধরো x এর মান 1`）、append は target_first で begin が空（`xs তালিকায় 1 যোগ করো`）、inc / dec / repeat / return は begin が空、比較は begin も sep も空で、後置詞を end に置く（`x 3 এর চেয়ে ছোট হয়`）。funcapp は func_first のまま
- 注意: word_segment は U+0980〜U+09FF（母音記号・ヴィラーマ・ノクタを含む）なので、ベンガル文字の語どうしは空白で区切る。য় / ড় / ঢ় は NFC（য + ় など 2 コードポイント）で書いた。入力側の正規化が違うと別の文字列になるので注意。属格 -এর は、ラテン文字の名前には空白を空けて別語として書く形にした（`x এর মান`）。比較の sep が空なのは、2 つの名詞を並べる文だから。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | মন্তব্য: | mantabya | 高 | コメントの印（: まで含む） |
| set | ধরো | dhoro（ধরা「仮定する」の命令法） | 高 | 数学の「x の値を 1 とせよ」にあたる定型 |
| to（set x to 1） | এর মান | er man（〜の値） | 高 | `ধরো x এর মান 1` =「x の値を 1 とせよ」 |
| append | যোগ করো | jog koro「加えよ」 | 高 | `xs তালিকায় 1 যোগ করো` |
| to（append 1 to xs） | তালিকায় | talikay（তালিকা「リスト」+ 処格 -য়） | 高 | 「リスト xs に」 |
| increase | বাড়াও | baRao（বাড়ানো「増やす」の命令法） | 高 |  |
| decrease | কমাও | komao（কমানো「減らす」の命令法） | 高 |  |
| if | যদি | jodi | 高 |  |
| is equal to | এর সমান হয় | er soman hoy（〜に等しい） | 高 |  |
| is not equal to | এর সমান নয় | er soman noy | 高 |  |
| is less than | এর চেয়ে ছোট হয় | er cheye choto hoy（〜より小さい） | 高 |  |
| is greater than | এর চেয়ে বড় হয় | er cheye boro hoy（〜より大きい） | 高 |  |
| is at most | এর চেয়ে ছোট বা সমান হয় | er cheye choto ba soman hoy | 高 |  |
| is at least | এর চেয়ে বড় বা সমান হয় | er cheye boro ba soman hoy | 高 |  |
| else | নাহলে | nahole | 高 |  |
| repeat | পুনরাবৃত্তি করো | punorabritti koro「繰り返せ」 | 高 | `3 বার পুনরাবৃত্তি করো:` |
| times | বার | bar「回」 | 高 |  |
| break | থামো | thamo（থামা「止まる」の命令法） | 中 | 定訳は確認できていない |
| define | ফাংশন | phangshon（英語 function の借用） | 高 | 名詞を置いた |
| return | ফেরত দাও | ferot dao「返せ」 | 高 | `x ফেরত দাও` |
| true | সত্য | sotyo | 高 |  |
| false | মিথ্যা | mithya | 高 |  |
| none | কিছুই নেই | kichhui nei「何もない」 | 中 | Python の None の訳。শূন্য「ゼロ」・নাল（借用）も候補 |
| print | ছাপাও | chhapao（ছাপানো「印刷する」の命令法） | 高 |  |
| absolute | পরমমান | poromman（পরম「絶対」+ মান「値」） | 高 |  |
| boolean | বুলিয়ান | buliyan（借用） | 中 |  |
| character | অক্ষর | okkhor「文字」 | 高 |  |
| float | দশমিক | doshomik「小数」 | 中 |  |
| integer | পূর্ণসংখ্যা | purnoshonkha「整数」 | 高 |  |
| length | দৈর্ঘ্য | doirghyo | 高 |  |
| list | তালিকা | talika | 高 |  |
| maximum | সর্বোচ্চ | sorboccho | 高 |  |
| minimum | সর্বনিম্ন | sorbonimno | 高 |  |
| ordinal | কোড | kod（借用） | 中 |  |
| range | পরিসর | porishor | 高 |  |
| round | রাউন্ড | raund（英語 round の借用） | 中 | ベンガル語の語（পূর্ণ করা など）は確認できていない |
| sorted | সাজানো | sajano「並べた」 | 高 |  |
| to_text | পাঠ্য | pathyo「テキスト」 | 中 | স্ট্রিং（借用）も使われる |
| sum | যোগফল | jogphol | 高 |  |
| add | যোগ | jog | 高 |  |
| subtract | বিয়োগ | biyog | 高 |  |
| times_of | গুণ | gun | 高 |  |
| divide | ভাগ | bhag | 高 |  |
| modulo | ভাগশেষ | bhagshesh | 高 |  |
| power | ঘাত | ghat | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
