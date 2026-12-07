"""FineWeb2 の指定言語について、文書数・語数・文字数を数える（BYOL の段階に当てはめる用）。

使い方（Mac のターミナルで）:
    cd ~/GIT/kolang/fineweb2_count
    python3 -m pip install --user pyarrow   # pyarrow が無い場合だけ
    python3 count_words.py              # 既定の言語
    python3 count_words.py asm_Beng     # 言語を指定（config 名を並べる）

- 語数は空白区切り（text.split()）で数える。FineWeb2 公式の語数の数え方とは違う可能性がある。
- ダウンロード前に合計サイズを表示し、確認してから取得する。
- 結果は同じフォルダの result.csv に書く（言語を指定したときは result_<config>.csv）。
"""
import csv, json, os, sys, urllib.request

DATASET = "HuggingFaceFW/fineweb-2"
CONFIGS = [
    "kal_Latn",   # グリーンランド語
    "brx_Deva",   # ボド語
    "mni_Beng",   # メイテイ語（ベンガル文字）
    "mni_Latn",   # メイテイ語（ラテン文字）
    "mni_Mtei",   # メイテイ語（メイテイ文字）
    "ike_Cans",   # イヌクティトゥット語（東カナダ）
    "quy_Latn",   # ケチュア語（アヤクチョ）
    "quz_Latn",   # ケチュア語（クスコ）
]
SPLITS = ["train", "test"]
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")

def tier(words):
    if words <= 5e6: return "極低 (Extreme-Low)"
    if words <= 2e9: return "低 (Low)"
    if words <= 1e11: return "中 (Mid)"
    return "高 (High)"

def list_files(config, split):
    url = f"https://huggingface.co/api/datasets/{DATASET}/tree/main/data/{config}/{split}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            items = json.load(r)
    except Exception as e:
        print(f"  [{config}/{split}] 一覧を取得できず: {e}")
        return []
    return [(it["path"], it.get("size", 0)) for it in items if it["path"].endswith(".parquet")]

def main():
    global CONFIGS
    if len(sys.argv) > 1:
        CONFIGS = sys.argv[1:]
    try:
        import pyarrow.parquet as pq
    except ImportError:
        sys.exit("pyarrow がありません。 python3 -m pip install --user pyarrow を実行してください。")

    plan = {c: [] for c in CONFIGS}
    for c in CONFIGS:
        for s in SPLITS:
            plan[c] += list_files(c, s)
    total = sum(sz for fs in plan.values() for _, sz in fs)
    for c, fs in plan.items():
        print(f"{c:10s} ファイル {len(fs)} 個, {sum(sz for _, sz in fs)/1e6:.1f} MB")
    print(f"合計 {total/1e6:.1f} MB をダウンロードします。")
    if input("続けますか？ [y/N] ").strip().lower() != "y":
        sys.exit("中止しました。")

    os.makedirs(CACHE, exist_ok=True)
    rows = []
    for c, fs in plan.items():
        docs = words = chars = 0
        for path, _ in fs:
            local = os.path.join(CACHE, path.replace("/", "__"))
            if not os.path.exists(local):
                url = f"https://huggingface.co/datasets/{DATASET}/resolve/main/{path}"
                print(f"  取得: {path}")
                urllib.request.urlretrieve(url, local)
            t = pq.read_table(local, columns=["text"])
            for text in t.column("text").to_pylist():
                docs += 1
                words += len(text.split())
                chars += len(text)
        rows.append([c, docs, words, chars, tier(words) if fs else "データなし"])
        print(f"{c:10s} 文書 {docs:,} / 語 {words:,} / 文字 {chars:,} → {rows[-1][-1]}")

    out = "result.csv" if len(sys.argv) == 1 else "result_" + "_".join(CONFIGS) + ".csv"
    with open(os.path.join(HERE, out), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["config", "documents", "words_whitespace", "chars", "byol_tier"])
        w.writerows(rows)
    print(f"{out} に保存しました。")

if __name__ == "__main__":
    main()
