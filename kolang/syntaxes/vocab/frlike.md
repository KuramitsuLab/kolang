# frlike（フランス語）の語彙

- 言語: フランス語　文字: ラテン文字（é è ê à â î ô ù û ç などを使う）　FineWeb2 の資源量の段階: 高
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: assign を value_first にした（`mets 1 dans x`）。append は enlike と同じ value_first（`ajoute 1 à xs`）。funcapp は func_first のまま
- 注意: 命令法（tu の形）で統一。a・y・et・ou のような 1〜2 文字の語は、変数名との衝突を避けるため、先頭の語には使わない（à は ASCII でないので予約語にならない）。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | remarque: | remarque | 高 | コメントの印（: まで含む）。フランス語の組版では : の前に空白を置くが、記号なので詰めた |
| set | mets | mettre の命令法 | 高 | assign は value_first: mets 1 dans x。affecte x à 1 も自然だが、dans を使う形を採用 |
| to（set x to 1） | dans | — | 高 | 「x に」の dans |
| append | ajoute | ajouter の命令法 | 高 |  |
| to（append 1 to xs） | à | — | 高 | 「〜に」。非 ASCII なので予約語にならない |
| increase | incrémente | incrémenter の命令法 | 高 |  |
| decrease | décrémente | décrémenter の命令法 | 高 |  |
| if | si | — | 高 |  |
| is equal to | est égal à | — | 高 |  |
| is not equal to | est différent de | — | 高 |  |
| is less than | est inférieur à | — | 高 | plus petit que も可 |
| is greater than | est supérieur à | — | 高 |  |
| is at most | est inférieur ou égal à | — | 高 |  |
| is at least | est supérieur ou égal à | — | 高 |  |
| else | sinon | — | 高 |  |
| repeat | répète | répéter の命令法 | 高 |  |
| times | fois | — | 高 |  |
| break | arrête | arrêter の命令法 | 中 | interromps / sors（de la boucle）も候補 |
| define | définis | définir の命令法 | 高 |  |
| return | renvoie | renvoyer の命令法 | 高 | retourne も可 |
| true | vrai | — | 高 |  |
| false | faux | — | 高 |  |
| none | rien | — | 中 | Python の None の訳。nul / aucun も候補 |
| print | affiche | afficher の命令法 | 高 |  |
| absolute | absolu | — | 中 | valeur absolue の略 |
| boolean | booléen | — | 高 |  |
| character | caractère | — | 高 |  |
| float | flottant | — | 高 |  |
| integer | entier | — | 高 |  |
| length | longueur | — | 高 |  |
| list | liste | — | 高 |  |
| maximum | maximum | — | 高 |  |
| minimum | minimum | — | 高 |  |
| ordinal | code | — | 中 | 文字コード |
| range | intervalle | — | 中 | plage も使われる |
| round | arrondi | — | 高 |  |
| sorted | trié | — | 高 |  |
| to_text | texte | — | 高 | chaîne も定訳。英語の変数名 text とぶつからないよう texte |
| sum | somme | — | 高 |  |
| add | additionne | additionner の命令法 | 高 | 自作の名前 addition（HumanEval の問題が定義する）とぶつかるため、名詞でなく命令法にした |
| subtract | soustrais | soustraire の命令法 | 高 |  |
| times_of | multiplie | multiplier の命令法 | 高 |  |
| divide | divise | diviser の命令法 | 高 |  |
| modulo | reste | — | 高 | modulo も可 |
| power | puissance | — | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
