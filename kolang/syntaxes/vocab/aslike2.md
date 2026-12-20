# aslike2（アッサム語）の語彙

- 言語: アッサム語　文字: ベンガル・アッサム文字　FineWeb2 の資源量の段階: 低
- 土台: aslike.json（構造は同じ。辞書照合に基づいて語彙だけ直した版。仮名）
- 照合: `_dict/checks/vocab_check_aslike.md`（判定 ✅ 一致 / △ 近い / ✗ 不一致 / ？ 見つからない。私の知識は根拠に使っていない）
- 直し方: ✗ と、△ のうち辞書にはっきりした形がある語だけ変えた。？ は原則変えない。辞書にない語は「造語」「借用」と明記した
- 注意: 命令形（-ক）は辞書で確認できないものが多く、「造語（語幹は実在）」として残した。構造（語順・ブロック・呼び出し・添字）は aslike2.json の構造のまま。

| 英語の元の語 | 訳語 | 変更 | 旧判定 | 旧照合での辞書の語 | 旧照合の根拠の資料 | メモ |
|---|---|---|---|---|---|---|
| note:（コメント） | মন্তব্য: | 変更なし | ✅ | মন্তব্য | MS: comment → মন্তব্য (Noun)／Xobdo core: মন্তব্য ← remark; comment |  |
| set | ধৰক | 変更なし | △ | ধৰা（語幹） | kaikki: ধৰা (verb) cause to catch / begin / suppose, imagine。MS: set → ছেট（名詞、集合） | 造語（命令形は辞書になし） |
| to（set x to 1） | ৰ মান | 変更なし | △ | ৰ（属格）＋ মান（値） | MS: value → মান (Noun)／Xobdo: মান ← quantity; magnitude; value。属格の ৰ は Xobdo の語義文に多数（見出し語の ৰ は別の語「待つ」） | 造語または借用（辞書にはっきりした形がない） |
| append | যোগ কৰক | 変更なし | ✅ | যোগ কৰক | MS: add → যোগ কৰক (Verb)／Xobdo: যোগ ← addition |  |
| to（append 1 to xs） | তালিকাত | 変更なし | ✅ | তালিকা＋ত（処格） | তালিকা: Xobdo core ← list／MS。তালিকাত は Xobdo の語義文に 26 件（例: সদস্য তালিকাত নাম লিখা） |  |
| increase | বঢ়াওক | 変更なし | △ | বঢ়োৱা（動詞） | kaikki: বঢ়োৱা (verb) to increase／বাঢ়া (verb) to increase。Xobdo: পৰিবৰ্দ্ধন 他（名詞） | 造語（語幹は実在、命令形は 0 件） |
| decrease | কমাওক | 変更なし | △ | কমোৱা（動詞） | Xobdo core: কমোৱা ← lessening … decrease／kaikki: কমোৱা, কমা (verb) to decrease | 造語（語幹は実在、命令形は 0 件） |
| if | যদি | 変更なし | ✅ | যদি | Xobdo core・EngAsmBodo: যদি ← if（word used to put forward a condition） |  |
| is equal to | ৰ সমান হয় | 変更なし | ✅ | সমান হয় | Xobdo: সমান ← equal／語義文に「সমান হয়」4 件（…সমকোণৰ সমান হয়） |  |
| is not equal to | ৰ সমান নহয় | 変更なし | ✅ | সমান নহয় | Xobdo: নহয় ← not／語義文に「সমান নহয়」2 件 |  |
| is less than | তকৈ সৰু হয় | 変更なし | ✅ | তকৈ সৰু | সৰু: Xobdo ← small。তকৈ は語義文に 247 件、「তকৈ সৰু」が 37 件（শূন্যতকৈ সৰু） |  |
| is greater than | তকৈ ডাঙৰ হয় | 変更なし | ✅ | তকৈ ডাঙৰ | ডাঙৰ: Xobdo ← big; large／語義文に「তকৈ ডাঙৰ」75 件（আটাইতকৈ ডাঙৰ） |  |
| is at most | তকৈ সৰু বা সমান হয় | 変更なし | △ | তকৈ সৰু বা সমান | সৰু বা: 語義文 27 件。সমান বা: 8 件。「তকৈ সৰু বা সমান」の連なりは未確認 | 造語または借用（辞書にはっきりした形がない） |
| is at least | তকৈ ডাঙৰ বা সমান হয় | 変更なし | △ | তকৈ ডাঙৰ বা সমান | 同上（ডাঙৰ） | 造語または借用（辞書にはっきりした形がない） |
| else | নহ’লে | 変更（綴り） | △ | নহ’লে（アポストロフィ付き） | kaikki: নহ’লে (adv) otherwise。今の語 নহলে は 0 件 | 辞書の綴りに合わせた。ASCII の `'` で書いた নহ'লে も読む（文字列とは衝突しない。kolang check で確認） |
| repeat | পুনৰাবৃত্তি কৰক | 変更なし | △ | পুনৰাবৃত্তি（名詞） | Xobdo: পুনৰাবৃত্তি ← repetition; recurrence。MS: repeat → পৌণঃপুনিক / loop → লুপ কৰক (Verb) | 名詞「繰り返し」は実在。কৰক を付けた形は造語 |
| times | বাৰ | 変更なし | △ | বাৰ（回） | kaikki: বাৰ (num) twelve ／ Xobdo: বাৰ ← day; twelve。語義文に「এবাৰ」（一度）が多数 | 造語または借用（辞書にはっきりした形がない） |
| break | ৰখাওক | 変更（？） | ？ | —（今の語 ৰওক） | ৰওক は 0 件。近い語: ৰোৱা (verb) to wait / to remain / to stop（kaikki）、ৰখাওক (Verb) stop（MS）、প্ৰস্থান কৰক exit（MS） | MS の stop の訳を流用。ループの脱出に合うかは未確認。旧 ৰওক は全資料で 0 件 |
| define | ফলন | 変更なし | △ | ফাংছন（MS）／ ফলন（Xobdo） | Xobdo: ফলন ← function; mapping（数学の関数）／kaikki: ফলন (noun) function／MS: function → ফাংছন／MS: define → নিৰ্ধাৰণ | 実在の「関数」の語。MS は借用の ফাংছন。造語ではないが、動詞部分は別（下の文法語） |
| return | ঘূৰাই দিয়ক | 変更なし | △ | ঘূৰাই দিয়া | Xobdo EngAsmBodo: ঘূৰ্ ← comeback; revert; return／語義文に「ঘূৰাই দিয়া」12 件（返す・戻す）／MS: return → return（そのまま） | 造語（「ঘূৰাই দিয়া」は実在、命令形は 0 件） |
| true | সত্য | 変更なし | ✅ | সত্য | Xobdo: সত্য ← true; truth |  |
| false | মিছা | 変更なし | ✅ | মিছা | Xobdo: মিছা ← lie; untrue; false; hoax／kaikki: lie, false |  |
| none | একো নাই | 変更なし | △ | একো নাই | একো: kaikki (pron) anything。নাই: Xobdo ← no; not; don't have | 造語（部品は実在） |
| print | প্ৰিণ্ট | 変更なし | △ | মুদ্ৰণ（印刷） | Xobdo: মুদ্ৰণ ← printing／MS: Print Preview → মূদ্ৰণ পূৰ্বলোকন。今の語 প্ৰিণ্ট は見出し語になし（プ্ৰিণ্টাৰ printer は Xobdo にある） | 借用（辞書の মুদ্ৰণ は名詞「印刷」で、画面出力の語ではない） |
| absolute | নিৰংকুশ | 変更（✗） | ✗ | নিৰংকুশ | Xobdo EngAsmBodo: নিৰংকুশ ← absolute／MS: absolute positioning → নিৰংকুশ স্থানাধীন | 旧 পৰম は「最上の」で absolute ではなかった |
| boolean | বুলিয়ন | 変更（△） | △ | বুলিয়ন | MS: Boolean expression → বুলিয়ন অভিব্যক্তি | MS の綴りに合わせた |
| character | আখৰ | 変更なし | △ | বৰ্ণ（MS）／ আখৰ（Xobdo） | MS: character → বৰ্ণ (Noun)／Xobdo: আখৰ ← letter; script／kaikki: আখৰ letter, character | 造語または借用（辞書にはっきりした形がない） |
| float | ফ্লট | 変更（✗） | ✗ | ফ্লট | MS: float → ফ্লট (Noun)（データ型）／MS・Xobdo: দশমিক ← decimal | 旧 দশমিক は decimal の訳。float は MS の借用 ফ্লট |
| integer | পূৰ্ণ সংখ্যা | 変更（△） | △ | পূৰ্ণ সংখ্যা（空白あり） | Xobdo core: পূৰ্ণ সংখ্যা ← integer／MS: integer → পূর্ণ সংখ্যা | 辞書は 2 語（空白あり）。名前に空白を含む |
| length | দৈৰ্ঘ্য | 変更なし | ✅ | দৈৰ্ঘ্য | Xobdo: দৈৰ্ঘ্য ← length／MS: length → দৈর্ঘ্য |  |
| list | তালিকা | 変更なし | △ | সূচী（MS）／ তালিকা（Xobdo） | MS: list → সূচী／Xobdo: তালিকা ← table; list; spreadsheet／kaikki: তালিকা list | 造語または借用（辞書にはっきりした形がない） |
| maximum | সৰ্বাধিক | 変更なし | ✅ | সৰ্বাধিক | Xobdo: সৰ্বাধিক ← maximum |  |
| minimum | সৰ্বনিম্ন | 変更なし | ✅ | সৰ্বনিম্ন | Xobdo: সৰ্বনিম্ন ← minimal; minimum |  |
| ordinal | বৰ্ণ ক’ড | 変更（✗） | ✗ | বৰ্ণ ক'ড（文字コード） | MS: character code / code point → বৰ্ণ ক'ড／MS: ordinal number → ক্ৰমিক স্থিতিসূচক সংখ্যা | MS: character code。MS の ক'ড の `'` は U+2019 に変えた（文字列の `'` と衝突させないため）。名前に空白を含む |
| range | পৰিসৰ | 変更なし | ✅ | পৰিসৰ | Xobdo: পৰিসৰ ← extent; expanse; scope; range |  |
| round | ৰাউণ্ড | 変更なし | ✗ | ঘূৰণীয়া（丸い） | kaikki: ঘূৰণীয়া (adj) round, spherical／গোল round。MS: ROUND は関数名のまま | 借用（辞書に「丸める」の語がない。MS は ROUND をそのまま使う） |
| sorted | সজোৱা | 変更なし | △ | চৰ্ট কৰক（MS の sort） | MS: sort → চৰ্ট কৰক (Verb)。今の সজোৱা は kaikki: (verb) to decorate / arrange, organise | 造語または借用（辞書にはっきりした形がない） |
| to_text | পাঠ | 変更なし | △ | পাঠ（text） | MS: text → পাঠ (Noun)／Xobdo: পাঠ ← reading; text／MS: string → ষ্ট্ৰিং | 造語または借用（辞書にはっきりした形がない） |
| sum | যোগফল | 変更なし | ✅ | যোগফল | Xobdo: যোগফল ← total |  |
| add | যোগ | 変更なし | ✅ | যোগ | Xobdo: যোগ ← addition／MS: add → যোগ কৰক |  |
| subtract | বিয়োগ | 変更なし | ✅ | বিয়োগ | Xobdo: বিয়োগ ← subtraction／MS: subtract → বিয়োগ কৰক |  |
| times_of | পূৰণ | 変更なし | ✅ | পূৰণ | Xobdo: পূৰণ ← multiplication |  |
| divide | হৰণ | 変更なし | ✅ | হৰণ | Xobdo: হৰণ ← division（同じ綴りの別語「盗み」もある）／MS: division |  |
| modulo | ভাগশেষ | 変更なし | ✅ | ভাগশেষ | Xobdo: ভাগশেষ ← remainder |  |
| power | ঘাত | 変更なし | ✅ | ঘাত | Xobdo: ঘাত ← power; exponent |  |
| md5 | md5 | 変更なし | ✅ | md5 | MS: MD5 → MD5 |  |
