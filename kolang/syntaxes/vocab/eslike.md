# eslike（スペイン語）の語彙

- 言語: スペイン語　文字: ラテン文字（á é í ó ú ü ñ を使う）　FineWeb2 の資源量の段階: 高
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: なし（enlike と同じ。assign は target_first、append は value_first、funcapp は func_first）
- 注意: 単独の短い語（a, y, o, e）をキーワードにすると、変数名 a と衝突して予約語になるので避けた（`agrega 1 al final de xs`）。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | nota: | nota | 高 | コメントの印（: まで含む） |
| set | establece | establecer の命令法 | 高 | asigna も自然だが、assign の op に前置詞 a を使うと予約語 a になるので establece … en にした |
| to（set x to 1） | en | en | 高 | 「x を 1 に」の en |
| append | agrega | agregar の命令法 | 高 | añade も可（ñ を含まない agrega を採用） |
| to（append 1 to xs） | al final de | — | 高 | 「〜の末尾に」。前置詞 a だけだと変数名 a が予約語になるため |
| increase | incrementa | incrementar の命令法 | 高 | プログラミングの定訳 |
| decrease | decrementa | decrementar の命令法 | 高 | 同上（aumenta / disminuye も自然） |
| if | si | — | 高 |  |
| is equal to | es igual a | — | 高 |  |
| is not equal to | es distinto de | — | 高 | no es igual a も可 |
| is less than | es menor que | — | 高 |  |
| is greater than | es mayor que | — | 高 |  |
| is at most | es menor o igual que | — | 高 |  |
| is at least | es mayor o igual que | — | 高 |  |
| else | en caso contrario | — | 高 | si no も可 |
| repeat | repite | repetir の命令法 | 高 |  |
| times | veces | — | 高 |  |
| break | interrumpe | interrumpir の命令法 | 中 | rompe / sal（del bucle）も候補。定訳は「break」のまま使うことも多い |
| define | define | — | 高 | definir の命令法。英語と同じ綴り |
| return | devuelve | devolver の命令法 | 高 | retorna も可 |
| true | verdadero | — | 高 |  |
| false | falso | — | 高 |  |
| none | ninguno | — | 中 | Python の None の訳。nulo も使われる |
| print | imprime | imprimir の命令法 | 高 |  |
| absolute | absoluto | — | 高 | valor absoluto |
| boolean | booleano | — | 高 |  |
| character | carácter | — | 高 |  |
| float | flotante | — | 高 | número de punto flotante。decimal は Python の別モジュール名なので避けた |
| integer | entero | — | 高 |  |
| length | longitud | — | 高 |  |
| list | lista | — | 高 |  |
| maximum | máximo | — | 高 |  |
| minimum | mínimo | — | 高 |  |
| ordinal | código | — | 中 | 文字コード（ordinal の訳としては codepoint） |
| range | rango | — | 高 |  |
| round | redondea | redondear の命令法 | 高 |  |
| sorted | ordenado | — | 高 |  |
| to_text | texto | — | 高 | cadena も定訳。英語の変数名 text とぶつからないよう texto |
| sum | sumatoria | — | 中 | Python の sum の訳。suma は add に使うため |
| add | suma | — | 高 |  |
| subtract | resta | — | 高 |  |
| times_of | multiplica | multiplicar の命令法 | 高 |  |
| divide | divide | dividir の命令法 | 高 |  |
| modulo | módulo | — | 高 | resto も可 |
| power | potencia | — | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
