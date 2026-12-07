# zhlike（中国語（普通話））の語彙

- 言語: 中国語（普通話）　文字: 漢字（簡体字）　FineWeb2 の資源量の段階: 高
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: なし（enlike と同じ。assign は target_first、append は value_first、funcapp は func_first）。コロン（if・else・repeat・def の末尾）は `[:：]` で、半角・全角を読み、出力は半角
- 注意: word_segment は ASCII だけ（日本語版と同じ）。漢字は語の区切りに含めないので、`令x为1` のように空白なしでも読める。出力は読みやすさのため空白を入れる。「小于」が「小于等于」の前半にマッチしないよう、lt / gt に先読みを付けた。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | 注释: | zhùshì | 高 | コメントの印。半角・全角どちらのコロンも読む（注释[:：]） |
| set | 令 | lìng「〜とする」 | 高 | 数学の「令 x 为 1」（x を 1 とする）の定型 |
| to（set x to 1） | 为 | wéi「〜である」 | 高 |  |
| append | 把 | bǎ（目的語を前に出す助詞） | 中 | `把 1 追加到 xs` |
| to（append 1 to xs） | 追加到 | zhuījiā dào「〜に追加する」 | 高 |  |
| increase | 加一 | jiā yī「1 を足す」 | 中 | `将 x 加一`。自增 / 增加 も候補 |
| decrease | 减一 | jiǎn yī「1 を引く」 | 中 | 同上 |
| if | 如果 | rúguǒ | 高 |  |
| is equal to | 等于 | děngyú | 高 |  |
| is not equal to | 不等于 | bù děngyú | 高 |  |
| is less than | 小于 | xiǎoyú | 高 |  |
| is greater than | 大于 | dàyú | 高 |  |
| is at most | 小于等于 | xiǎoyú děngyú | 高 |  |
| is at least | 大于等于 | dàyú děngyú | 高 |  |
| else | 否则 | fǒuzé | 高 |  |
| repeat | 重复 | chóngfù | 高 |  |
| times | 次 | cì | 高 |  |
| break | 跳出循环 | tiàochū xúnhuán「ループを抜ける」 | 高 |  |
| define | 定义 | dìngyì | 高 |  |
| return | 返回 | fǎnhuí | 高 |  |
| true | 真 | zhēn | 高 |  |
| false | 假 | jiǎ | 高 |  |
| none | 空 | kōng | 中 | Python の None の訳。无 / 空值 も使われる |
| print | 打印 | dǎyìn | 高 | 输出 も可 |
| absolute | 绝对值 | juéduìzhí | 高 |  |
| boolean | 布尔 | bù'ěr | 高 |  |
| character | 字符 | zìfú | 高 |  |
| float | 浮点数 | fúdiǎnshù | 高 |  |
| integer | 整数 | zhěngshù | 高 |  |
| length | 长度 | chángdù | 高 |  |
| list | 列表 | lièbiǎo | 高 |  |
| maximum | 最大值 | zuìdàzhí | 高 |  |
| minimum | 最小值 | zuìxiǎozhí | 高 |  |
| ordinal | 编码 | biānmǎ | 中 | 「字符编码」の略。码点 も候補 |
| range | 范围 | fànwéi | 高 |  |
| round | 四舍五入 | sìshě wǔrù | 高 |  |
| sorted | 排序后 | páixù hòu「並べ替えた後」 | 中 | 已排序 も候補 |
| to_text | 字符串 | zìfúchuàn | 高 |  |
| sum | 求和 | qiúhé | 高 |  |
| add | 加 | jiā | 高 | 1 文字。`加(1, 2)` と書ける |
| subtract | 减 | jiǎn | 高 |  |
| times_of | 乘 | chéng | 高 |  |
| divide | 除 | chú | 高 |  |
| modulo | 取余 | qǔyú | 高 |  |
| power | 幂 | mì | 高 | 乘方 も可 |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |

文法語（enlike にはなく、この言語の語順・活用のために足した語）

| 役割 | 語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| inc_begin | 将 | jiāng（目的語を前に出す助詞） | 中 | inc / dec の `将 x 加一` |
