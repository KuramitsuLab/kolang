"""`kolang table_errors`: `kolang eval --model` の結果（jsonl）の失敗を種類ごとに数える。

種類: ok（合格）/ parse（構文エラー）/ name（NameError）/ timeout / runtime（そのほかの実行時エラー）
/ mismatch（実行は終わったが doctest が不一致）/ other（分類できない）。
CSV・PNG（matplotlib、遅延 import）・LaTeX 表（booktabs）に書ける。
"""
import csv
import json
import os
import re
from collections import Counter
from typing import Optional

KINDS = ["ok", "parse", "name", "timeout", "runtime", "mismatch", "other"]
LABELS = {"ok": "pass", "parse": "parse error", "name": "NameError", "timeout": "timeout",
          "runtime": "runtime error", "mismatch": "doctest mismatch", "other": "other"}
COLORS = {"ok": "#4c9f70", "parse": "#d1495b", "name": "#edae49", "timeout": "#8d6a9f",
          "runtime": "#00798c", "mismatch": "#6c757d", "other": "#cccccc"}


def classify(rec: dict) -> str:
    """1 問の記録を種類に分ける。"""
    d = rec.get("doctest")
    if d and d.get("ok"):
        return "ok"
    m = (rec.get("error_message") or "").strip()
    if "ParseError" in m:
        return "parse"
    if "NameError" in m:
        return "name"
    if "TimeoutError" in m or "秒を超えた" in m:
        return "timeout"
    if "不一致" in m or (not m and d):
        return "mismatch"
    if m:
        return "runtime"
    return "other"


def read_runs(paths: list) -> list:
    """jsonl を読み、1 ファイル 1 行の dict（label, 種類ごとの件数, total, names）にする。"""
    runs = []
    for path in paths:
        recs = []
        with open(path, encoding="utf-8") as fh:
            recs = [json.loads(line) for line in fh if line.strip()]
        if not recs:
            continue
        counts = Counter(classify(r) for r in recs)
        names: Counter = Counter()
        for r in recs:
            mm = re.search(r"NameError: name '([^']*)'", r.get("error_message") or "")
            if mm:
                names[mm.group(1)] += 1
        first = recs[0]
        stem = os.path.basename(path)[:-len(".jsonl")].replace("kolangeval_", "")
        runs.append({"path": path, "stem": stem, "syntax": first.get("syntax") or "",
                     "model": first.get("model") or "", "context": first.get("context") or "",
                     "total": len(recs), "counts": counts, "names": names})
    labels = Counter(f"{r['syntax']} / {r['model']}" for r in runs)
    for r in runs:
        base = f"{r['syntax']} / {r['model']}"
        if not r["syntax"] or labels[base] > 1:       # 衝突したら context やファイル名で区別する
            base = f"{base} [{r['context'] or r['stem']}]" if r["syntax"] else r["stem"]
        r["label"] = base
    return runs


def display_parts(run: dict) -> tuple:
    """図と表に出すラベルを (1 行目, 2 行目) に分ける。CSV の label は変えない。

    1 行目は `シンタックス / モデル`（モデルの `claude-` は省く）。カスケードの括弧の中身
    `(funcapp,stdlib,...)` は 2 行目にする（なければ空）。
    """
    if not run["syntax"]:
        return run["stem"], ""
    syn, paren, rest = run["syntax"].partition("(")
    group = paren + rest
    model = run["model"].removeprefix("claude-")
    suffix = run["label"][len(f"{run['syntax']} / {run['model']}"):]      # 衝突の区別 ` [context]`
    return f"{syn} / {model}{suffix}", group


def sort_runs(runs: list, by: str) -> list:
    if by == "name":
        return sorted(runs, key=lambda r: r["label"])
    return sorted(runs, key=lambda r: (-r["counts"]["ok"] / r["total"], r["label"]))


def rate(run: dict, kind: str = "ok") -> float:
    return run["counts"][kind] / run["total"]


def text_table(runs: list) -> str:
    w = max(len(r["label"]) for r in runs)
    head = f"{'':{w}s} " + " ".join(f"{k:>8s}" for k in KINDS) + "    pass@1"
    lines = [head]
    for r in runs:
        lines.append(f"{r['label']:{w}s} " + " ".join(f"{r['counts'][k]:8d}" for k in KINDS)
                     + f"  {rate(r):7.1%}")
    return "\n".join(lines) + "\n"


def write_csv(runs: list, path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["label", "syntax", "model", "context", "total", *KINDS, "pass@1"])
        for r in runs:
            w.writerow([r["label"], r["syntax"], r["model"], r["context"], r["total"],
                        *[r["counts"][k] for k in KINDS], f"{rate(r):.4f}"])


def tex_escape(s: str) -> str:
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"),
                 ("#", r"\#"), ("$", r"\$"), ("{", r"\{"), ("}", r"\}")):
        s = s.replace(a, b)
    return s


def write_tex(runs: list, path: str) -> None:
    kinds = [k for k in KINDS if k == "ok" or any(r["counts"][k] for r in runs)]
    lines = [r"\begin{tabular}{l" + "r" * (len(kinds) + 1) + "}", r"\toprule",
             "Syntax / model & " + " & ".join(tex_escape(LABELS[k]) for k in kinds) + r" & pass@1 \\",
             r"\midrule"]
    for r in runs:
        cells = [str(r["counts"][k]) for k in kinds] + [f"{100 * rate(r):.1f}\\%"]
        first, group = display_parts(r)
        cell = tex_escape(first)
        if group:
            cell = r"\shortstack[l]{" + cell + r" \\ \hspace{1em}" + tex_escape(group) + "}"
        lines.append(cell + " & " + " & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def write_png(runs: list, path: str) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9, 0.45 * len(runs) + 1.4))
    ys = list(range(len(runs)))[::-1]                # 先頭の行を上にする
    left = [0.0] * len(runs)
    for k in KINDS:
        vals = [100 * rate(r, k) for r in runs]
        if not any(vals):
            continue
        ax.barh(ys, vals, left=left, color=COLORS[k], label=LABELS[k], height=0.7)
        left = [a + b for a, b in zip(left, vals)]
    ax.set_yticks(ys)
    ax.set_yticklabels(["\n".join(p for p in display_parts(r) if p) for r in runs], fontsize=8)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.5, len(runs) - 0.5)               # 上下の余白を詰める
    ax.set_xlabel("% of problems")
    ax.legend(ncol=len(KINDS), loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def top_names(runs: list, n: int) -> str:
    total: Counter = Counter()
    for r in runs:
        total.update(r["names"])
    if not total or n <= 0:
        return ""
    return "NameError の上位: " + ", ".join(f"{k}({v})" for k, v in total.most_common(n)) + "\n"


def run(paths: list, csv_path: Optional[str] = None, png_path: Optional[str] = None,
        tex_path: Optional[str] = None, sort: str = "pass", names: int = 10) -> str:
    runs = sort_runs(read_runs(paths), sort)
    if not runs:
        raise ValueError("読める記録がない")
    if csv_path:
        write_csv(runs, csv_path)
    if tex_path:
        write_tex(runs, tex_path)
    if png_path:
        write_png(runs, png_path)
    return text_table(runs) + top_names(runs, names)
