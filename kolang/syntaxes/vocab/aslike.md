# aslike（アッサム語）の語彙

- 言語: アッサム語　文字: ベンガル・アッサム文字（アッサム語の字形 ৰ U+09F0 / ৱ U+09F1 を使う）　FineWeb2 の資源量の段階: 低
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: 動詞を文末に置く。enlike のオプションの範囲: assign は target_first（`ধৰক x ৰ মান 1`）、append は target_first で begin が空（`xs তালিকাত 1 যোগ কৰক`）、inc / dec / repeat / return は begin が空、比較は begin も sep も空で、後置詞を end に置く（`x 3 তকৈ সৰু হয়`）。funcapp は func_first のまま。構造は bnlike と同じ
- 注意: アッサム語は、ベンガル語と文字の多くを共有するが、র を ৰ（U+09F0）、ৱ（U+09F1）で書く。語彙・活用はベンガル語と異なる。私の知識は部分的で、命令形（丁寧形 -ক）を中心に、確信のない形（বঢ়াওক、কমাওক、ৰওক、নহলে）は自信「低」にした。否定の「নহ'লে」は、アポストロフィを含む正書法が普通だと思うが、記号を避けて নহলে と書いた。য় / ড় / ঢ় は NFC（2 コードポイント）で書いた。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | মন্তব্য: | montobyo | 中 | コメントの印（: まで含む） |
| set | ধৰক | dhorok（ধৰা「仮定する」の丁寧な命令形） | 中 | ベンガル語の ধরো に当たる形として選んだ。定訳は確認できていない |
| to（set x to 1） | ৰ মান | or man（〜の値） | 中 | 属格 ৰ は名前と別語で書く形にした |
| append | যোগ কৰক | jog korok「加えよ」 | 中 |  |
| to（append 1 to xs） | তালিকাত | talikat（তালিকা「リスト」+ 処格 -ত） | 中 | 「リスト xs に」 |
| increase | বঢ়াওক | boraok（বঢ়োৱা「増やす」の命令形） | 低 | 活用形に自信がない |
| decrease | কমাওক | komaok（কমোৱা「減らす」の命令形） | 低 | 活用形に自信がない |
| if | যদি | jodi | 高 |  |
| is equal to | ৰ সমান হয় | or soman hoy（〜に等しい） | 中 |  |
| is not equal to | ৰ সমান নহয় | or soman nohoy | 中 | নহয়「〜でない」 |
| is less than | তকৈ সৰু হয় | toikoi soru hoy（〜より小さい） | 中 | তকৈ「〜より」、সৰু「小さい」 |
| is greater than | তকৈ ডাঙৰ হয় | toikoi dangor hoy（〜より大きい） | 中 | ডাঙৰ「大きい」 |
| is at most | তকৈ সৰু বা সমান হয় | toikoi soru ba soman hoy | 中 |  |
| is at least | তকৈ ডাঙৰ বা সমান হয় | toikoi dangor ba soman hoy | 中 |  |
| else | নহলে | nohole「そうでなければ」 | 低 | アポストロフィ入りの নহ'লে が正書法だと思う |
| repeat | পুনৰাবৃত্তি কৰক | punorabritti korok「繰り返せ」 | 中 |  |
| times | বাৰ | bar「回」 | 中 |  |
| break | ৰওক | rouk（ৰোৱা「待つ・止まる」の命令形） | 低 | 定訳は確認できていない |
| define | ফলন | pholon「関数」 | 中 | 数学の「関数」を表す語。ফাংশ্যন（借用）も使われるかもしれない |
| return | ঘূৰাই দিয়ক | ghurai diyok「返せ」 | 中 |  |
| true | সত্য | sotyo | 高 |  |
| false | মিছা | misa「偽・嘘」 | 中 |  |
| none | একো নাই | eko nai「何もない」 | 中 |  |
| print | প্ৰিণ্ট | print（英語の借用） | 中 | アッサム語の語は確認できていない |
| absolute | পৰম | porom「絶対」 | 中 |  |
| boolean | বুলিয়ান | buliyan（借用） | 中 |  |
| character | আখৰ | akhor「文字」 | 中 |  |
| float | দশমিক | doshomik「小数」 | 中 |  |
| integer | পূৰ্ণসংখ্যা | purnoshonkha「整数」 | 中 |  |
| length | দৈৰ্ঘ্য | doirghyo | 中 |  |
| list | তালিকা | talika | 中 |  |
| maximum | সৰ্বাধিক | sorbadhik | 中 |  |
| minimum | সৰ্বনিম্ন | sorbonimno | 中 |  |
| ordinal | কোড | kod（借用） | 低 |  |
| range | পৰিসৰ | porishor | 中 |  |
| round | ৰাউণ্ড | raund（借用） | 低 | アッサム語の語は確認できていない |
| sorted | সজোৱা | sojowa「整えられた」 | 低 | 語の意味に自信がない |
| to_text | পাঠ | path「文章」 | 低 |  |
| sum | যোগফল | jogphol | 中 |  |
| add | যোগ | jog | 中 |  |
| subtract | বিয়োগ | biyog | 中 |  |
| times_of | পূৰণ | puron | 中 |  |
| divide | হৰণ | horon | 中 |  |
| modulo | ভাগশেষ | bhagshesh | 中 |  |
| power | ঘাত | ghat | 中 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
