# qulike2（ケチュア語（アヤクチョ方言））の語彙

- 言語: ケチュア語（アヤクチョ方言）　文字: ラテン文字（南部ケチュア語の統一綴り）　FineWeb2 の資源量の段階: 低
- 土台: qulike.json（構造は同じ。辞書照合に基づいて語彙だけ直した版。仮名）
- 照合: `_dict/checks/vocab_check_qulike.md` と `_dict/checks/qulike_minedu.md`（優先順位: 教育省 > runasimi.de・Microsoft）（判定 ✅ 一致 / △ 近い / ✗ 不一致 / ？ 見つからない。私の知識は根拠に使っていない）
- 直し方: ✗ と、△ のうち辞書にはっきりした形がある語だけ変えた。？ は原則変えない。辞書にない語は「造語」「借用」と明記した
- 注意: アヤクチョ（チャンカ）形の綴りを使う。教育省の語彙集（2021）は全権利留保のため、見出し語・訳語・ページ番号だけを書いた（ページは 1 ページずれることがある）。語彙集に載っていない語は、これまでの照合（runasimi.de・Microsoft・kaikki）の判定のまま。Microsoft の用語集はクスコ方言（quz）。関数呼び出しや比較の連なりなど構造は qulike と同じ。旧版 qulike の kutipay は qulike2 では読めない。

| 英語の元の語 | 訳語 | 変更 | 旧判定 | 旧照合での辞書の語 | 旧照合の根拠の資料 | メモ |
|---|---|---|---|---|---|---|
| note:（コメント） | yuyay: | 変更なし | △ | yuyay（思考・記憶） | runasimi（統一綴り列）: yuyay ← memoria; pensamiento; idea（名詞）／MS: comment → rimasqa (Noun)（runasimi では rimasqa は『述語』） | 「考え」の語。コメントの語としては造語 |
| set | churay | 変更なし | ✅ | churay | runasimi: churay ← poner; colocar; depositar; ubicar（アヤクチョ列にもある）／kaikki: to put, place, lay, set | MINEDU に載っていない。runasimi アヤクチョ列で確認 |
| to（set x to 1） | -ta | 変更なし | ✅ | -ta（対格） | runasimi（アヤクチョ列にもある）: -ta ← [ACUSATIVO]; a; [objeto]／kaikki: accusative |  |
| append | yapay | 変更なし | ✅ | yapay | runasimi: yapay ← añadir; agregar; aumentar（動詞、他動）／MS: add → yapay (Verb)／kaikki: to add, augment |  |
| to（append 1 to xs） | -ta | 変更なし | ✅ | -ta（対格） | 同上 |  |
| increase | wiñachiy | 変更なし | △ | wiñachiy（育てる） | runasimi: wiñachiy ← criar; hacer crecer o acrecentar; educar（アヤクチョ列にはなし）。yapay ← aumentar; incrementar（v.tr.） | MINEDU の aumentar は yapay だが、append・add が使用中で衝突するため残した（語彙集では aumentar = yapay） |
| decrease | pisiyachiy | 変更なし | ✅ | pisiyachiy | runasimi: pisiyachiy ← disminuir; reducir; rebajar（アヤクチョ列にもある） | MINEDU の disminuir は qichuy だが、subtract が使用中のため残した。runasimi のアヤクチョ列で disminuir を確認 |
| if | sichus | 変更なし | ✅ | sichus | runasimi: sichus ← si (asunción); wenn (Annahme)（conj.） | MINEDU に載っていない。runasimi の統一綴り列・クスコ列で確認（アヤクチョ列にはない） |
| is equal to | -wan kikin kaptin | 変更なし | △ | -wan kikin kaptin | -wan ✅（instrumental。アヤクチョ列にもある）／kikin ✅（similar; igual; mismo。アヤクチョ列は統一綴りのみ）／kay ✅（ser; estar; to be）／-pti ✅（kaikki: subordinate clauses） | 造語（部品 kikin は MINEDU p.81 で確認、kaptin の連なりは組み立て） |
| is not equal to | -wan mana kikin kaptin | 変更なし | △ | -wan mana kikin kaptin | mana ✅（ningún; no; アヤクチョ列にもある） | 造語（組み立て） |
| is less than | -manta aswan uchuy kaptin | 変更なし | △ | -manta aswan uchuy kaptin | -manta ✅（ablative。アヤクチョ列にもある）／aswan ✅（más）／uchuy ✅（pequeño; bajo） | 造語（aswan は MINEDU で確認、連なりは組み立て） |
| is greater than | -manta aswan hatun kaptin | 変更なし | △ | -manta aswan hatun kaptin | hatun ✅（grande; vasto。クスコ）／kaikki: big, tall, grand | 造語（組み立て） |
| is at most | -manta aswan uchuy utaq kikin kaptin | 変更なし | △ | -manta aswan uchuy utaq kikin kaptin | utaq ✅（conj. o; or。統一綴り列・クスコ列） | 造語（組み立て） |
| is at least | -manta aswan hatun utaq kikin kaptin | 変更なし | △ | -manta aswan hatun utaq kikin kaptin | 同上 | 造語（組み立て） |
| else | mana chayri | 変更（✗） | ✗ | mana chayri | runasimi（統一綴り列）: mana chayri ← de lo contrario; else; otherwise; sonst／kaikki: chayri ← or; otherwise | **runasimi の統一綴り列のみで確認、アヤクチョ方言では未確認**。MINEDU には載っていない。旧 mana chayqa は全資料で 0 件 |
| repeat | kutiy | 変更（★） | ✅ | kutipay | runasimi（クスコ列）: kutipay ← contestar; rehacer; volver a hacer; repetir／MS: loop → kutipay (Verb) | MINEDU p.86 repetir → kutiy。旧 kutipay は MINEDU で「順番に続ける」。旧判定 ✅ はクスコ列のみの確認だった |
| times | kuti | 変更なし | ✅ | kuti | runasimi（クスコ列）: kuti ← vez; ocasión; veces（-mal）／kaikki: kuti ← (noun) instance, times | MINEDU p.79（iskay kuti）で確認 |
| break | sayay | 変更なし | ✅ | sayay | runasimi（統一綴り列）: sayay ← detenerse; parar; ponerse de pie（動詞）／kaikki: to stop, to halt, to stand up | MINEDU に載っていない。runasimi の統一綴り列・クスコ列で確認 |
| define | rurana | 変更なし | △ | rurana（作業） | runasimi（統一綴り列）: rurana ← tarea; obligación; trabajo; quehacer; ocupación／MS: function → llankay puririna, LLAMKAYNIN | 造語（実在の「仕事・務め」の語 rurana を流用）。MINEDU に載っていない |
| return | kutichiy | 変更なし | ✅ | kutichiy | runasimi: kutichiy ← contestar; responder; hacer volver; devolver; retornar（アヤクチョ列にもある）／kaikki: to send back, give back, return | MINEDU に載っていない。runasimi アヤクチョ列で確認 |
| true | chiqaq | 変更なし | ✅ | chiqaq | runasimi（クスコ列）: chiqaq ← verdadero / verdad／MS では actual の訳 | **クスコの資料のみで確認**（runasimi クスコ列）。アヤクチョ列・統一綴り列に chiqaq はない。MINEDU は固有名詞の中の chiqap だけを記す |
| false | llulla | 変更なし | ✅ | llulla | runasimi: llulla ← mentiroso; falso; mentira／kaikki: untrue, false | runasimi で確認 |
| none | mana imapas | 変更なし | ✅ | mana imapas | runasimi（アヤクチョ列にもある）: mana imapas ← nada; ninguna cosa; nothing | アヤクチョ列で確認。MINEDU は別の語 mana mayqanpas を載せる |
| print | qillqay | 変更なし | △ | qillqay（書く） | runasimi: qillqay ← escribir; dibujar; escritura／kaikki: to write | 造語（「書く」を流用）。印刷・表示の語は資料にない |
| absolute | absoluto | 変更なし | ？ | — | absoluto は全資料に 0 件（スペイン語の綴り） | 造語または借用（辞書にはっきりした形がない） |
| boolean | booleano | 変更なし | ？ | — | booleano は 0 件 | 造語または借用（辞書にはっきりした形がない） |
| character | sanampa | 変更（✗） | ✗ | sananpa | MS: character → sananpa (Noun) | MINEDU p.87 signo → sanampa。MS の character は sananpa（クスコ・綴りが 1 字違う）で、MINEDU の綴りを優先 |
| float | chunkachasqa | 変更（？） | ？ | — | MS: float → float（そのまま）。decimal は MS の関数名 DECIMAL だけ | MINEDU p.78 decimales → chunkachasqakuna。**語彙集の複数形 chunkachasqakuna から推定した単数形**（語彙集に単数形の見出しはない） |
| integer | kawki | 変更（✗） | ✗ | llapan | MS: integer → llapan (Noun)（A natural number, zero…） | MINEDU p.80 entero → kawki（p.84 kawki yupakuna）。旧 entero は借用で資料に 0 件 |
| length | suni | 変更（✗） | ✗ | takyaynin | MS: length → takyaynin (Noun) | MINEDU p.82 largo → suni（p.83 suni tupusqa）。旧 sunin は runasimi で地名 |
| list | lista | 変更なし | ✅ | lista | MS: list → lista (Noun)（クスコ） | 借用（MS で確認） |
| maximum | kuraq | 変更（△） | △ | aswan hatun（組み立て） | aswan ✅（más）／hatun ✅（grande） | MINEDU p.83 mayor → kuraq。kuraq はもとは「年上」の語でもあり、MINEDU が算数の「大きい方」に使っている |
| minimum | sullka | 変更（△） | △ | aswan uchuy（組み立て） | aswan ✅／uchuy ✅（pequeño）／pisi ✅（escaso; mínimo。アヤクチョ列にもある） | MINEDU p.83 menor → sullka（チャンカ形。クスコ形は sullk'a）。もとは「年下」の語でもあり、MINEDU が算数の「小さい方」に使っている |
| ordinal | kodigo | 変更なし | ？ | — | kodigo は 0 件。MS: character code は取得資料の範囲では訳語なし | 造語または借用（辞書にはっきりした形がない） |
| range | tupu | 変更なし | △ | tupu（尺度） | MS: measure → tupu (Noun)／runasimi（クスコ列）: tupu ← medida（長さ・重さ・体積）／kaikki: measure of weight or land | 意味がずれたまま（tupu は「尺度」）。代わりの語は見つからない |
| round | muyuchiy | 変更なし | △ | muyuchiy（回す） | runasimi（統一綴り列）: muyuchiy ← volver; dar vueltas a; girar; hacer girar | 意味がずれたまま（muyuchiy は「回す」）。数値の丸めの語は見つからない |
| sorted | ñiqichasqa | 変更なし | ✗ | ñiqinchay（語幹） | MS: sort → ñiqinchay (Verb)（クスコ）／runasimi（統一綴り列）: ñiqinchay ← ordenar; to put into order | 旧判定 ✗（ñiqinchay が正しい）だったが、MINEDU p.84 に ordenar → ñiqichay があり、ñiqichasqa は ñiqichay + 完了分詞 -sqa。MINEDU を優先して残した |
| to_text | qillqasqa | 変更（✅→★） | ✅ | qillqa | MS: text → qillqa (Noun)（クスコ）／runasimi: qillqa ← letra; carta; escritura／kaikki: letter, symbol, writing | MINEDU p.68 texto → qillqasqa。qillqa は「文字」（p.69 grafía・letra） |
| sum | yapa | 変更（△） | △ | llapan（すべて） | runasimi: llapan ← todos; all; everything／MS: global → llapan、integer → llapan | MINEDU p.87 suma → yapa。旧 llapan は「すべて」。append・add の yapay と頭がそろうが、読み分けは kolang check で確認 |
| add | yapay | 変更なし | ✅ | yapay | MS: add → yapay (Verb) |  |
| subtract | qichuy | 変更なし | ✅ | qichuy | MS: subtract → qichuy (Verb)／runasimi: qichuy ← quitar; despojar; arrebatar（アヤクチョ列は『recobrar』の語義） |  |
| times_of | mirachiy | 変更なし | ✅ | mirachiy | runasimi: mirachiy ← multiplicar; procrear; reproducir; aumentar（統一綴り列。MS は copy / playback の訳に使う） |  |
| divide | rakiy | 変更なし | ✅ | rakiy | runasimi: rakiy ← dividir; distribuir; repartir（アヤクチョ列にもある）／kaikki: rak'iy の別綴り |  |
| modulo | puchu | 変更なし | ✅ | puchu | runasimi: puchu ← sobra; resto; residuo（アヤクチョ列にもある）／kaikki: rest, remainder, leftover |  |
| power | potencia | 変更なし | ？ | — | potencia は 0 件 | 造語または借用（辞書にはっきりした形がない） |
| md5 | md5 | 変更なし | ✅ | md5 | MS: MD5 → MD5 |  |
| acc | -ta | 変更なし | ✅ | -ta | runasimi（アヤクチョ列）: -ta ← [ACUSATIVO] |  |
| loc | -man | 変更なし | ✅ | -man | runasimi（アヤクチョ列）: -man ← [DATIVO]; para; a; hacia／kaikki: allative or dative case |  |
| topic | -qa | 変更なし | ✅ | -qa | runasimi（アヤクチョ列）: -qa ← [tópico]; [información ya conocida]／kaikki: marks the topic of the sentence |  |
