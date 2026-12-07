# rulike（ロシア語）の語彙

- 言語: ロシア語　文字: キリル文字　FineWeb2 の資源量の段階: 高
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: なし（enlike と同じ。assign は target_first、append は value_first、funcapp は func_first）
- 注意: キーワードはすべてキリル文字なので、ASCII の名前は予約語と衝突しない。語の区切り（word_segment）にキリル文字を入れたので、キリル語どうし・キリル語と ASCII の名前のあいだには空白が要る。命令法（ты の形）で統一。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | примечание: | primechaniye | 高 | コメントの印（: まで含む） |
| set | присвой | prisvoy（присвоить の命令法） | 高 | `присвой x значение 1` =「x に値 1 を代入せよ」 |
| to（set x to 1） | значение | znacheniye「値」 | 高 |  |
| append | добавь | dobav'（добавить の命令法） | 高 |  |
| to（append 1 to xs） | в конец | v konets「末尾に」 | 高 | `добавь 1 в конец xs` |
| increase | увеличь | uvelich'（увеличить の命令法） | 高 |  |
| decrease | уменьши | umen'shi（уменьшить の命令法） | 高 |  |
| if | если | yesli | 高 |  |
| is equal to | равно | ravno | 高 | 「x равно 3」 |
| is not equal to | не равно | ne ravno | 高 |  |
| is less than | меньше | men'she | 高 | 「меньше или равно」の前半にマッチしないよう先読みを付けた |
| is greater than | больше | bol'she | 高 | 同上 |
| is at most | меньше или равно | men'she ili ravno | 高 |  |
| is at least | больше или равно | bol'she ili ravno | 高 |  |
| else | иначе | inache | 高 |  |
| repeat | повтори | povtori（повторить の命令法） | 高 |  |
| times | раз | raz | 高 | `повтори 3 раз:`。раза / раз は数で変わるので、変わらない раз に統一 |
| break | прерви | prervi（прервать の命令法） | 高 |  |
| define | определи | opredeli（определить の命令法） | 高 |  |
| return | верни | verni（вернуть の命令法） | 高 |  |
| true | истина | istina | 高 |  |
| false | ложь | lozh' | 高 |  |
| none | ничего | nichego | 中 | 「何も（ない）」。Python の None の訳。пусто / ничто も候補 |
| print | выведи | vyvedi（вывести の命令法） | 高 |  |
| absolute | модуль | modul' | 高 |  |
| boolean | логическое | logicheskoye | 高 | логическое значение |
| character | символ | simvol | 高 |  |
| float | дробное | drobnoye | 高 | дробное число |
| integer | целое | tseloye | 高 | целое число |
| length | длина | dlina | 高 |  |
| list | список | spisok | 高 |  |
| maximum | максимум | maksimum | 高 |  |
| minimum | минимум | minimum | 高 |  |
| ordinal | код | kod | 中 | 文字コード |
| range | диапазон | diapazon | 高 |  |
| round | округли | okrugli（округлить の命令法） | 高 |  |
| sorted | отсортированный | otsortirovannyy | 高 |  |
| to_text | строка | stroka | 高 |  |
| sum | сумма | summa | 高 |  |
| add | сложи | slozhi（сложить の命令法） | 高 |  |
| subtract | вычти | vychti（вычесть の命令法） | 高 |  |
| times_of | умножь | umnozh'（умножить の命令法） | 高 |  |
| divide | раздели | razdeli（разделить の命令法） | 高 |  |
| modulo | остаток | ostatok | 高 |  |
| power | степень | stepen' | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |
