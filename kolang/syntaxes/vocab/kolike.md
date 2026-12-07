# kolike（韓国語）の語彙

- 言語: 韓国語　文字: ハングル　FineWeb2 の資源量の段階: 中
- 土台: enlike.json（indent レイアウト、字句は同じ。キーワードと標準関数名だけを変えた）
- 語順・配置の変更: 動詞を文末に置く。enlike のオプションの範囲: assign は target_first で begin が空（`x에 1 대입`）、append は target_first で begin が空（`xs에 1 추가`）、inc / dec は begin が空（`x 증가`）、repeat は begin が空（`3번 반복:`）、比較は begin が空（`x가 3보다 작으면`）。funcapp は func_first のまま
- 注意: word_segment は ASCII だけ（日本語版と同じ）。助詞は名前の直後に付ける。主格助詞（가 / 이）と共同格（과 / 와）は直前の音（받침の有無）で変わるが、名前（x, n など）の読みで決まって機械的に選べないので、**どちらも読み、出力は 가 / 과 に固定**した。目的格助詞（을 / 를）は、同じ理由で省いた（`x에 1 대입`）。

| 英語の元の語 | 訳語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| note:（コメント） | 주석: | jusok | 高 | コメントの印（: まで含む） |
| set | 대입 | daeip「代入」 | 高 | `x에 1 대입`。名詞形で、文末の動詞の代わり |
| to（set x to 1） | 에 | e（与格・位格） | 高 | 名前の直後に付ける |
| append | 추가 | chuga「追加」 | 高 | `xs에 1 추가` |
| to（append 1 to xs） | 에 | e | 高 |  |
| increase | 증가 | jeungga「増加」 | 高 | `x 증가` |
| decrease | 감소 | gamso「減少」 | 高 |  |
| if | 만약 | manyak「もし」 | 高 |  |
| is equal to | 과 같으면 | gwa gateumyeon（〜と同じなら） | 中 | 과 / 와 は直前の音で変わる。両方読み、出力は 과 |
| is not equal to | 과 같지 않으면 | gwa gatji anheumyeon | 中 | 同上 |
| is less than | 보다 작으면 | boda jageumyeon（〜より小さければ） | 高 |  |
| is greater than | 보다 크면 | boda keumyeon（〜より大きければ） | 高 |  |
| is at most | 이하이면 | iha-imyeon（〜以下なら） | 高 |  |
| is at least | 이상이면 | isang-imyeon（〜以上なら） | 高 |  |
| else | 아니면 | animyeon「そうでなければ」 | 高 | 그렇지 않으면 も可 |
| repeat | 반복 | banbok「繰り返し」 | 高 | `3번 반복:` |
| times | 번 | beon「〜回」 | 高 |  |
| break | 중단 | jungdan「中断」 | 高 |  |
| define | 함수 | hamsu「関数」 | 高 | `함수 f(a, b):`。「定義」の動詞ではなく名詞を置いた |
| return | 반환 | banhwan「返却」 | 高 | `반환 x` |
| true | 참 | cham | 高 |  |
| false | 거짓 | geojit | 高 |  |
| none | 없음 | eopseum「ない・なし」 | 高 |  |
| print | 출력 | chulryeok | 高 |  |
| absolute | 절댓값 | jeoldaetgap | 高 |  |
| boolean | 논리값 | nolli-gap | 高 | 불 / 부울 も使われる |
| character | 문자 | munja | 高 |  |
| float | 실수 | silsu | 高 |  |
| integer | 정수 | jeongsu | 高 |  |
| length | 길이 | giri | 高 |  |
| list | 리스트 | riseuteu | 高 | 목록 も定訳 |
| maximum | 최댓값 | choedaetgap | 高 |  |
| minimum | 최솟값 | choesotgap | 高 |  |
| ordinal | 문자코드 | munja-kodeu | 中 |  |
| range | 범위 | beomwi | 高 |  |
| round | 반올림 | banollim | 高 |  |
| sorted | 정렬 | jeongryeol | 高 |  |
| to_text | 문자열 | munjayeol | 高 |  |
| sum | 합계 | hapgye | 高 |  |
| add | 더하기 | deohagi | 高 |  |
| subtract | 빼기 | ppaegi | 高 |  |
| times_of | 곱하기 | gophagi | 高 |  |
| divide | 나누기 | nanugi | 高 |  |
| modulo | 나머지 | nameoji | 高 |  |
| power | 거듭제곱 | geodeupjegop | 高 |  |
| md5 | md5 | — | 高 | 標準名のまま（ハッシュの名前。訳さない） |

文法語（enlike にはなく、この言語の語順・活用のために足した語）

| 役割 | 語 | 読み・ローマ字 | 自信 | メモ |
|---|---|---|---|---|
| subj | 가 | ga（主格助詞。이 も読む） | 中 | 比較の「x が」。直前の音で 가 / 이 |
