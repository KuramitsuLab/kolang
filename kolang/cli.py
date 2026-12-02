"""kolang コマンド。

    kolang --list                          使えるシンタックスの一覧
    kolang --show lisplike                 書き方の例
    kolang show_snippet jalike [NAME...]       スニペット（カスケード検査用の AST。snippet.py）をそのシンタックスで表示
    kolang show_ebnf jalike                    そのシンタックスの BNF（kolang.md の規則を、そのシンタックスの記号で）
    kolang conv prog.py -f pylike -t jalike    シンタックスの変換（ファイルなしなら標準入力、-o で出力先）
    kolang conv prog.ko -t jalike              .ko なら -f は不要（1 行目で指定）
    kolang conv prog.py -f pylike          構文チェックだけ（-t を省略）
    kolang run prog.ko                     .ko は 1 行目の ```シンタックス で指定（-f は不要）。
                                           同じ名前の prog.doctest があれば、続けてテストする
    kolang pass@1 humaneval/*.ko           .ko と .doctest を実行して pass@1 を計算する（--total 164 で分母を指定）
    kolang eval SYNTAX [-i FILE]           kolangeval.jsonl の正解（pylike）を SYNTAX に変換し、doctest で動作を確かめる
                                           （--model NAME [--context FILE] [-o OUT.jsonl] でモデルの生成を採点）
    kolang modelppl SYNTAX|all... [--model M]  シンタックスと LLM の親和度（NLL / PPL）。modelppl.csv に記録
    kolang run prog.py [-f pylike]         実行する（Python 互換。doctest 風の例は答え合わせ）
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Optional

from .combinators import ParseError
from .examples import show
from .kofile import is_ko, join_ko, map_blocks, split_ko
from .parser import make_parser, parse
from .syntax import SYNTAX_DIR, Syntax, load_syntax
from .unparser import convert


DOCTEST_EXTENSION = ".doctest"


class CliError(Exception):
    pass


def read_source(path: Optional[str]) -> str:
    if path is None:
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def read_program(path: Optional[str], spec: Optional[str]) -> tuple:
    """（コード, シンタックスの指定）。`.ko` は 1 行目の指定を使う（-f があれば -f が優先）。"""
    text = read_source(path)
    if is_ko(path):
        ko_spec, text = split_ko(text)
        spec = spec or ko_spec
    return text, spec


def load(name: str) -> Syntax:
    try:
        return load_syntax(name)
    except FileNotFoundError:
        raise CliError(f"シンタックスが見つかりません: {name!r}（kolang --list で一覧を表示）") from None


def add_convert_options(ap: argparse.ArgumentParser) -> None:
    ap.add_argument("file", nargs="?", help="入力ファイル（省略すると標準入力。.md は ```シンタックス のブロックをすべて変換）")
    ap.add_argument("-f", "--from", dest="src", metavar="SYNTAX",
                    help="入力のシンタックス（.ko ファイルなら不要。あれば -f が優先）")
    ap.add_argument("-t", "--to", dest="dst", metavar="SYNTAX",
                    help="出力のシンタックス（省略すると構文チェックだけ行う）")
    ap.add_argument("--no-rename", action="store_true",
                    help="変換で、標準ライブラリ関数の名前（print など）を書き換えない")
    ap.add_argument("--random-emit", "--random_emit", dest="random_emit", type=int, metavar="SEED",
                    help="emit に候補（配列）があるとき、SEED で選ぶ（省略すると常に最初）")
    ap.add_argument("-o", "--output", metavar="FILE",
                    help="出力先のファイル（省略すると標準出力。.ko なら ```シンタックス で包む）")


def build_conv_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang conv",
        description="シンタックスを変換する。-t を省略すると、構文チェックだけ行う。",
    )
    add_convert_options(ap)
    return ap


SUBCOMMANDS_HELP = """サブコマンド（kolang SUBCOMMAND -h で詳しい使い方）:
  conv FILE -t SYNTAX      シンタックスを変換する（-t なしは構文チェックだけ）
  run [FILE] [-f SYNTAX]   プログラムを実行する（-c CODE で文字列から。FILE なしの端末は対話モード）
  show_snippet SYNTAX      スニペット（カスケード検査用の AST）をそのシンタックスで表示する
  show_ebnf SYNTAX         そのシンタックスの記号で書いた BNF を表示する
  check SYNTAX             区切りの衝突（カスケード）の検査と、kolangeval.jsonl の正解（pylike）の変換 → doctest（pass@1）
  eval SYNTAX --model M    モデルに kolangeval.jsonl の問題を解かせて採点する
  pass@1 FILE.ko...        .ko と同名の .doctest を実行して pass@1 を出す
  cov FILE.ko...           構文と標準ライブラリ関数の使用回数を数える
  modelppl SYNTAX...       シンタックスと LLM の親和度（PPL）を測る（all で全シンタックス）

シンタックスは、名前（kolang --list に出るもの）か、JSON ファイルのパス、
カスケード（jalike:jslike(assign,block)）で指定する。"""


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang",
        description="kolang（こ言語）: 書き方（シンタックス）を選べる言語。"
                    "書き方の表示と、シンタックス間の変換ができる。",
        epilog=SUBCOMMANDS_HELP,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("--list", action="store_true", help="使えるシンタックスの一覧を表示する")
    ap.add_argument("--show", metavar="SYNTAX", help="シンタックスの書き方の例を表示する")
    return ap


def list_syntaxes() -> str:
    rows = []
    for path in sorted(SYNTAX_DIR.glob("*.json")):
        description = json.loads(path.read_text(encoding="utf-8")).get("description", "")
        rows.append((path.stem, description))
    width = max((len(n) for n, _ in rows), default=0)
    return "".join(f"{name:<{width}}  {desc}\n" for name, desc in rows)


def run(args: argparse.Namespace, ap: argparse.ArgumentParser) -> int:
    if args.list:
        sys.stdout.write(list_syntaxes())
        return 0
    if args.show:
        sys.stdout.write(show(load(args.show)))
        return 0
    ap.print_help()
    return 2


def convert_command(args: argparse.Namespace, ap: argparse.ArgumentParser) -> int:
    is_md = args.file is not None and args.file.endswith(".md")
    if args.src is None and not is_ko(args.file) and not is_md:
        ap.error("入力のシンタックスを -f/--from で指定してください（.ko ファイルなら不要）")

    if is_md:
        return convert_document(read_source(args.file), args)
    if is_ko(args.file) and args.dst is not None:
        raw = read_source(args.file)
        if len(re.findall(r"^```\S", raw, re.M)) > 1:
            return convert_document(raw, args)
    source, spec = read_program(args.file, args.src)
    src = load(spec)
    if args.dst is None:
        tree = make_parser(src)(source)
        print(f"OK: {len(tree.stmts)} 個の文")
        return 0
    text = convert(source, src, load(args.dst), rename=not args.no_rename,
                   random_emit=args.random_emit)
    if args.output:
        if is_ko(args.output):
            text = join_ko(args.dst, text)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


def convert_document(raw: str, args: argparse.Namespace) -> int:
    """複数の ```シンタックス ブロックがある .ko や、.md。各ブロックを変換し、文章はそのまま残す。
    -t がなければ、各ブロックを読めるか検査するだけ。

    -f があれば、info string のあるブロックすべてを -f として読む。
    なければ、info string がシンタックスとして読めるブロックだけ変換する（```bash などは触らない）。
    """
    dst = load(args.dst) if args.dst else None

    def one(spec: str, code: str):
        if args.src is None:
            try:
                load_syntax(spec, verify=False)
            except Exception:
                return None
        src = load(args.src or spec)
        if dst is None:
            make_parser(src)(code)
            return spec, code
        return args.dst, convert(code, src, dst,
                                 rename=not args.no_rename, random_emit=args.random_emit)

    text, n = map_blocks(raw, one)
    if n == 0:
        raise CliError("変換できるコードブロック（```シンタックス）がありません")
    if dst is None:
        print(f"OK: {n} 個のコードブロック")
        return 0
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


def build_run_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang run",
        description="プログラムを実行する（Python 互換の評価器）。"
                    "doctest 風の例（>>> 式 の次の行に JSON の答え）があれば、答え合わせをする。",
        epilog="終了コード: 0 成功 / 1 実行時エラーか doctest の不一致 / 2 使い方の誤り。",
    )
    ap.add_argument("file", nargs="?", help="プログラム（省略すると、端末なら対話モード、パイプなら標準入力を読む）")
    ap.add_argument("-c", "--command", metavar="CODE", help="ファイルの代わりに、このプログラムを実行する（python -c と同じ）")
    ap.add_argument("-f", "--from", dest="src", metavar="SYNTAX", default=None,
                    help="シンタックス（既定: .ko ならファイルの 1 行目、それ以外は pylike）。名前、JSON のパス、カスケード（jalike:jslike(assign,block)）")
    return ap


def load_program(path: Optional[str], spec: Optional[str]) -> tuple:
    """（シンタックス, プログラム, then）。`.ko` に同じ名前の `.doctest` があれば then に読む。"""
    from .unparser import defined_names
    source, spec = read_program(path, spec)
    syn = load(spec or "pylike")
    program = parse(source, syn)
    then = None
    if is_ko(path):
        doctest_path = os.path.splitext(path)[0] + DOCTEST_EXTENSION
        if os.path.isfile(doctest_path):         # 同じ名前の .doctest があれば、続けてテストする
            with open(doctest_path, encoding="utf-8") as f:
                then = parse(f.read(), syn, defined_names(program))   # 本体の自作の名前を見る
    return syn, program, then


def run_program(args: argparse.Namespace) -> int:
    from .pyeval import execute
    if args.command is not None:
        if args.file:
            raise CliError("-c とファイルは一緒に使えません")
        syn = load(args.src or "pylike")
        return execute(parse(args.command, syn), syntax=syn)
    if args.file is None and sys.stdin.isatty():       # ファイルなしで端末なら、対話モード
        from .repl import repl
        try:
            import readline                            # noqa: F401  あれば行編集と履歴が効く
        except ImportError:
            pass
        syn = load(args.src or "pylike")
        print(f"kolang（{syn.name}）。終了は Ctrl-D")
        return repl(syn)
    syn, program, then = load_program(args.file, args.src)
    return execute(program, syntax=syn, then=then)


def check_problem(path: str) -> tuple:
    """1 問を実行して（合格か, doctest の合格数, doctest の件数, 理由）を返す。

    合格 = 構文解析と実行が成功し、doctest が 1 件以上あって、すべて一致。プログラムの出力は捨てる。
    """
    import io
    from .pyeval import PyEval
    try:
        syn, program, then = load_program(path, None)
    except (CliError, ParseError, ValueError, KeyError, OSError) as e:
        return False, 0, 0, f"読めない: {e}"
    interp = PyEval(stdout=io.StringIO(), syntax=syn)
    reason = ""
    try:
        interp.run(program)
        if then is not None:
            interp.run(then)
    except Exception as e:                           # noqa: BLE001  Python と同じ形で理由にする
        reason = f"{'SyntaxError' if isinstance(e, SyntaxError) else type(e).__name__}: {e}"
    total = len(interp.doctests)
    passed = sum(1 for d in interp.doctests if d.ok)
    if not reason and total == 0:
        reason = "doctest がない"
    elif not reason and passed < total:
        reason = f"doctest が {total - passed} 件不一致"
    return not reason, passed, total, reason


def build_pass_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang pass@1",
        description="`.ko` と、同じ名前の `.doctest` を実行して、pass@1（合格した問題の割合）を計算する。"
                    "合格 = 実行がエラーなく終わり、doctest が 1 件以上あって、すべて一致。",
        epilog="終了コード: 0 すべて合格 / 1 不合格がある / 2 使い方の誤り。",
    )
    ap.add_argument("files", nargs="+", metavar="FILE.ko", help="問題のファイル（humaneval/*.ko など）")
    ap.add_argument("--total", type=int, metavar="N",
                    help="分母（問題の総数）。既定はファイルの数。変換できていない問題も数えるとき（HumanEval は 164）")
    return ap


def pass_command(args: argparse.Namespace) -> int:
    results = [(path, *check_problem(path)) for path in args.files]
    for path, ok, passed, total, reason in results:
        mark = "PASS" if ok else "FAIL"
        print(f"{mark}  {path}  doctest {passed}/{total}" + (f"  {reason}" if reason else ""))
    n_pass = sum(1 for r in results if r[1])
    denominator = args.total if args.total is not None else len(results)
    if denominator < len(results):
        raise CliError(f"--total {denominator} がファイルの数 {len(results)} より小さい")
    print(f"pass@1 = {n_pass}/{denominator} = {n_pass / denominator:.1%}" if denominator else "pass@1 = n/a（問題がない）")
    return 0 if n_pass == len(results) else 1


def build_problems_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang problems",
        description="`kolang eval --model` の結果（jsonl）を問題ごとに集計し、正解率と失敗の理由を CSV にする。"
                    "複数ファイルは、シンタックスやモデルをまたいで同じ task_id にまとめる。",
    )
    ap.add_argument("files", nargs="*", metavar="FILE.jsonl", help="結果ファイル（既定: results/*.jsonl）")
    ap.add_argument("-o", "--output", metavar="FILE.csv", help="出力先（既定: 標準出力）")
    ap.add_argument("-s", "--syntax", metavar="SYNTAX", help="このシンタックスの記録だけ集計する")
    ap.add_argument("-m", "--model", metavar="MODEL", help="このモデルの記録だけ集計する")
    return ap


def problems_command(args: argparse.Namespace) -> int:
    import glob
    from .problems import load_records, summarize, to_csv
    files = args.files or sorted(glob.glob("results/*.jsonl"))
    if not files:
        raise CliError("結果ファイルがない（results/*.jsonl か FILE を指定する）")
    recs = load_records(files)
    if args.syntax:
        recs = [r for r in recs if r.get("syntax") == args.syntax]
    if args.model:
        recs = [r for r in recs if r.get("model") == args.model]
    if not recs:
        raise CliError("該当する記録がない")
    text = to_csv(summarize(recs))
    if args.output:
        with open(args.output, "w", encoding="utf-8-sig", newline="") as f:    # Excel 用に BOM つき
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


def build_cov_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang cov",
        description="`.ko` が使っている構文（AST のノード。比較は演算子ごと）と標準ライブラリ関数の回数を、"
                    "全ファイル合計で数える。0 回のものも表に出す。doctest の式は数えない。",
    )
    ap.add_argument("files", nargs="+", metavar="FILE", help="プログラム（examples/*.ko など）")
    ap.add_argument("-f", "--from", dest="src", metavar="SYNTAX",
                    help="シンタックス（既定: .ko ならファイルの 1 行目、それ以外は pylike）")
    return ap


def cov_command(args: argparse.Namespace) -> int:
    from collections import Counter
    from .cov import count_program, report
    nodes: Counter = Counter()
    stdlib: Counter = Counter()
    for path in args.files:
        syn, program, _ = load_program(path, args.src)
        n, s = count_program(program, syn)
        nodes.update(n)
        stdlib.update(s)
    sys.stdout.write(report(nodes, stdlib))
    return 0


def build_eval_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang eval",
        description="モデル（--model）に kolangeval.jsonl の各問の prompt を渡してコードを生成し、"
                    "doctest で採点する。pass@1（合格した問題の割合）を出す。正解コードの変換は `kolang check`。",
        epilog="終了コード: 0 すべて合格 / 1 不合格がある / 2 使い方の誤り。",
    )
    ap.add_argument("syntax", metavar="SYNTAX", help="名前、JSON のパス、カスケード（jalike:jslike(assign,block)）")
    ap.add_argument("-i", "--input", metavar="FILE", help="問題の jsonl（既定: kolang/kolangeval.jsonl）")
    ap.add_argument("-t", "--task", metavar="ID", nargs="+",
                    help="この問題だけ評価する（HumanEval/0 または 0）")
    ap.add_argument("-d", "--difficulty", metavar="N", type=int, nargs="+",
                    help="この difficulty の問題だけ評価する（1〜5）")
    ap.add_argument("-q", "--quiet", action="store_true", help="不合格の問題だけ表示する")
    ap.add_argument("--model", metavar="NAME",
                    help="（必須。例: claude-haiku-5.5 / Qwen/Qwen2.5-Coder-1.5B-Instruct）このモデル（Hugging Face。claude- で始まれば Anthropic API。要 ANTHROPIC_API_KEY）に prompt を渡してコードを生成し、採点する。結果は jsonl で出す")
    ap.add_argument("--context", metavar="FILE", default="5shots",
                    help="（既定: 5shots）モデルに渡す言語の説明（--model のとき）。コンマ区切りで順に並べる（examples は入れない）: NAME（kolang/spec/NAME.md の ```pylike ブロックを SYNTAX に変換。guide / 3shots など）/ `snippet`（snippet.SNIPPETS）/ `ebnf`（show_ebnf の BNF）/ FILE（存在するファイルはそのまま）。`none` は空（システムメッセージなし）。例: --context 3shots,ebnf")
    ap.add_argument("-o", "--output", metavar="FILE", help="jsonl の出力先（--model のとき。既定: results/<context>/kolangeval_<syntax>_<model>[_d<N>].jsonl。- なら標準出力）")
    ap.add_argument("-v", "--verbose", action="store_true",
                    help="1 問ごとに、prompt・モデルの出力・採点結果を標準エラーへ表示する（--model のとき）")
    ap.add_argument("--resume", action="store_true",
                    help="出力の jsonl がすでにあれば、評価済みの問題を飛ばして続きから評価し、追記する（--model のとき。pass@1 は既存の行も含めて数える）")
    ap.add_argument("--trials", metavar="N", type=int, default=1,
                    help="（既定: 1）1 問あたりの試行回数。出力の jsonl があれば追記し、(問題, 試行) が評価済みなら飛ばす（--resume を含む）。n=1 の結果に後から --trials 3 で 2 回分を足せる。各行の trial（0 始まり）で区別する。2 以上のときは --temperature が要る（貪欲だと同じ出力になる）")
    ap.add_argument("--temperature", metavar="T", type=float,
                    help="サンプリングの温度。省くとモデルの既定（Anthropic API）か貪欲（HF）")
    return ap


def select_problems(args: argparse.Namespace) -> list:
    """-i / -t / -d で絞った評価問題（kolang check / eval）。"""
    from .kolangeval import DEFAULT_FILE, load_problems
    problems = load_problems(args.input or DEFAULT_FILE)
    if args.difficulty:
        problems = [p for p in problems if p.get("difficulty") in args.difficulty]
        if not problems:
            raise CliError(f"difficulty {args.difficulty} の問題がありません")
    if args.task:
        wanted = {t if "/" in t else f"HumanEval/{t}" for t in args.task}
        problems = [p for p in problems if p["task_id"] in wanted]
        if not problems:
            raise CliError(f"問題が見つかりません: {' '.join(args.task)}")
    return problems


def eval_command(args: argparse.Namespace) -> int:
    if not args.model:
        raise CliError("--model が要ります（例: --model claude-haiku-5.5 / --model Qwen/Qwen2.5-Coder-1.5B-Instruct。"
                       "正解コードの変換と採点は `kolang check SYNTAX`）")
    syn = load(args.syntax)
    return eval_model_command(args, syn, select_problems(args))


def build_check_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang check",
        description="シンタックスを検査する。(1) 区切りの衝突（構造検査。カスケードは、スニペットの出力 → パースも）、"
                    "(2) kolangeval.jsonl の各問の正解コード（pylike）を SYNTAX に変換し、読み直して、"
                    "doctest で動作を確かめる（pass@1）。",
        epilog="終了コード: 0 すべて合格 / 1 衝突か不合格がある / 2 使い方の誤り。",
    )
    ap.add_argument("syntax", metavar="SYNTAX", help="名前、JSON のパス、カスケード（jalike:jslike(assign,block)）")
    ap.add_argument("-i", "--input", metavar="FILE", help="問題の jsonl（既定: kolang/kolangeval.jsonl）")
    ap.add_argument("-t", "--task", metavar="ID", nargs="+",
                    help="この問題だけ評価する（HumanEval/0 または 0）")
    ap.add_argument("-d", "--difficulty", metavar="N", type=int, nargs="+",
                    help="この difficulty の問題だけ評価する（1〜5）")
    ap.add_argument("-q", "--quiet", action="store_true", help="不合格の問題だけ表示する")
    ap.add_argument("--no-eval", action="store_true", help="区切りの衝突の検査だけ行い、問題の採点はしない")
    return ap


def check_command(args: argparse.Namespace) -> int:
    from .kolangeval import evaluate
    from .syntax import collisions, load_syntax
    try:
        syn = load_syntax(args.syntax, verify=False)       # 警告でなく、ここで結果を表示する
    except FileNotFoundError:
        raise CliError(f"シンタックスが見つかりません: {args.syntax!r}（kolang --list で一覧を表示）") from None
    found = collisions(syn, True)                          # 単体のシンタックスも、スニペットの往復まで調べる
    ok = not found
    if found:
        print(f"NG  区切りが衝突している（{syn.name}）")
        for line in found:
            print(f"  {line}")
    else:
        print(f"OK  区切りの衝突なし（{syn.name}。構造検査、スニペットの往復）")
    if args.no_eval:
        return 0 if ok else 1
    results = evaluate(syn, select_problems(args))
    for r in results:
        if r.ok and args.quiet:
            continue
        print(f"{'SKIP' if r.skipped else 'PASS' if r.ok else 'FAIL'}  {r.task_id}  doctest {r.passed}/{r.total}"
              + (f"  {r.reason}" if r.reason else ""))
    scored = [r for r in results if not r.skipped]          # 正解がない問題は分母に入れない
    n_pass = sum(r.ok for r in scored)
    skipped = len(results) - len(scored)
    print(f"pass@1 = {n_pass}/{len(scored)} = {n_pass / max(len(scored), 1):.1%}  ({syn.name})"
          + (f"  スキップ {skipped}" if skipped else ""))
    return 0 if ok and n_pass == len(scored) else 1


def print_verbose(rec: dict) -> None:
    """`kolang eval --verbose`: 1 問分の prompt・出力・採点結果を標準エラーへ。"""
    d = rec["doctest"]
    bar = "=" * 70
    print(f"{bar}\n{rec['task_id']}  ({rec['syntax']}, {rec['model']})", file=sys.stderr)
    print(f"--- prompt ---\n{rec['prompt']}", file=sys.stderr)
    print(f"--- output ---\n{rec['output']}", file=sys.stderr)
    print(f"--- result ---\n{'PASS' if d['ok'] else 'FAIL'}  doctest {d['passed']}/{d['total']}"
          + (f"  {rec['error_message']}" if rec["error_message"] else ""), file=sys.stderr)


def read_done(path: str) -> dict:
    """`--resume` / `--trials`: 既存の jsonl を (task_id, trial) → 行 で返す（なければ空。壊れた行、特に末尾の書きかけは無視する。trial のない古い行は 0）。"""
    done = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    rec = json.loads(line)
                    done[(rec["task_id"], rec.get("trial") or 0)] = rec
                except (ValueError, KeyError, TypeError):
                    continue
    except FileNotFoundError:
        pass
    return done


def pass_summary(rows: list) -> str:
    """要約の 1 行。試行が 1 回なら `pass@1 = n/N`。複数なら、問題ごとの合格率の平均（pass@1）と、1 回でも通った割合。"""
    by_task: dict = {}
    for r in rows:
        by_task.setdefault(r["task_id"], []).append(bool(r["doctest"]["ok"]))
    trials = max((len(v) for v in by_task.values()), default=1)
    if trials <= 1:
        n_pass = sum(v[0] for v in by_task.values())
        return f"pass@1 = {n_pass}/{len(by_task)} = {n_pass / max(len(by_task), 1):.1%}"
    mean = sum(sum(v) / len(v) for v in by_task.values()) / len(by_task)
    anyp = sum(any(v) for v in by_task.values())
    return (f"pass@1 = {mean:.1%}（{len(by_task)} 問 × 最大 {trials} 試行の平均）、"
            f"pass@{trials} = {anyp}/{len(by_task)} = {anyp / len(by_task):.1%}（1 回でも通った）")


def eval_model_command(args: argparse.Namespace, syn: Syntax, problems: list) -> int:
    """モデルでコードを生成して採点し、1 問 1 行の jsonl を出す。要約は標準エラーへ。"""
    from .kolangeval import build_context, evaluate_recorded, default_output_name, is_claude, make_claude_generator, make_hf_generator
    try:
        context = build_context(syn, args.context)
    except OSError as e:
        raise CliError(f"--context を読めません: {e}")
    trials = max(getattr(args, "trials", 1) or 1, 1)
    temperature = getattr(args, "temperature", None)
    if trials > 1 and not temperature and not is_claude(args.model):
        raise CliError("--trials 2 以上の HF モデルには --temperature（例 0.8）が要ります（貪欲だと毎回同じ出力になる）")
    extra = {"temperature": temperature} if temperature is not None else {}      # 指定のときだけ渡す
    generate = (make_claude_generator if is_claude(args.model) else make_hf_generator)(args.model, context, **extra)
    path = args.output or default_output_name(syn, args.model, args.difficulty, args.context)
    if path != "-":
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    mode, done = "w", {}
    if getattr(args, "resume", False) or trials > 1:
        if path == "-":
            raise CliError("--resume と --trials は -o - と一緒に使えません")
        done = read_done(path)
        mode = "a"
        n_todo = sum((p["task_id"], t) not in done for p in problems for t in range(trials))
        print(f"続きから: 評価済み {len(done)} 件、残り {n_todo} 件", file=sys.stderr)
    rows = [r for r in done.values() if r["task_id"] in {p["task_id"] for p in problems}]
    out = sys.stdout if path == "-" else open(path, mode, encoding="utf-8")
    if mode == "a" and out.tell() > 0:
        with open(path, "rb") as f:                      # 書きかけの末尾の行があれば、改行で閉じてから追記する
            f.seek(-1, os.SEEK_END)
            if f.read(1) != b"\n":
                out.write("\n")
    try:
        for trial in range(trials):                      # 試行ごとに全問を回す（途中で止めても、前の試行は揃っている）
            todo = [p for p in problems if (p["task_id"], trial) not in done]
            for rec in evaluate_recorded(syn, todo, generate, args.model, args.context, trial):
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                out.flush()
                rows.append(rec)
                if getattr(args, "verbose", False):
                    print_verbose(rec)
    finally:
        if out is not sys.stdout:
            out.close()
    if out is not sys.stdout:
        print(f"出力: {path}", file=sys.stderr)
    print(f"{pass_summary(rows)}  ({syn.name}, {args.model})", file=sys.stderr)
    return 0 if all(r["doctest"]["ok"] for r in rows) else 1


def build_show_snippet_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang show_snippet",
        description="スニペット（カスケードの検査に使う AST。kolang/snippet.py）を、シンタックスで書いて表示する。",
    )
    ap.add_argument("syntax", metavar="SYNTAX", help="名前、JSON のパス、カスケード（jalike:jslike(assign,block)）")
    ap.add_argument("names", nargs="*", metavar="NAME", help="表示するスニペット（省略すると全部）")
    ap.add_argument("--list", action="store_true", help="スニペットの名前の一覧を表示する")
    return ap


def show_snippet_command(args: argparse.Namespace) -> int:
    from .snippet import SNIPPETS, show_snippets
    if args.list:
        sys.stdout.write("".join(f"{name}\n" for name in SNIPPETS))
        return 0
    sys.stdout.write(show_snippets(load(args.syntax), args.names))
    return 0


def build_show_ebnf_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang show_ebnf",
        description="シンタックスの BNF を表示する（kolang.md の規則を、そのシンタックスの記号で書いたもの）。",
    )
    ap.add_argument("syntax", metavar="SYNTAX", help="名前、JSON のパス、カスケード（jalike:jslike(assign,block)）")
    return ap


def show_ebnf_command(args: argparse.Namespace) -> int:
    from .ebnf import show_ebnf
    sys.stdout.write(show_ebnf(load(args.syntax)))
    return 0


def build_table_errors_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="kolang table_errors",
        description="`kolang eval --model` の結果（jsonl）を、失敗の種類（構文・NameError・タイムアウト・"
                    "実行時エラー・doctest 不一致）ごとに数える。標準出力に表を出し、CSV・PNG・LaTeX 表にも書ける。",
    )
    ap.add_argument("files", nargs="+", metavar="FILE.jsonl", help="結果ファイル（results/ の下）")
    ap.add_argument("--csv", metavar="PATH", help="CSV に書く")
    ap.add_argument("--png", metavar="PATH", help="積み上げ棒グラフ（matplotlib が要る）")
    ap.add_argument("--tex", metavar="PATH", help="LaTeX の表（booktabs）")
    ap.add_argument("--sort", choices=["pass", "name"], default="pass", help="並び順（既定: pass@1 の高い順）")
    ap.add_argument("--names", type=int, default=10, metavar="N",
                    help="NameError の名前を上位 N 個出す（既定 10。0 で出さない）")
    return ap


def table_errors_command(args: argparse.Namespace) -> int:
    from .table_errors import run as table_errors
    sys.stdout.write(table_errors(args.files, args.csv, args.png, args.tex, args.sort, args.names))
    return 0


def main(argv: Optional[list] = None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    try:
        if argv and argv[0] == "run":
            return run_program(build_run_parser().parse_args(argv[1:]))
        if argv and argv[0] == "pass@1":
            return pass_command(build_pass_parser().parse_args(argv[1:]))
        if argv and argv[0] == "cov":
            return cov_command(build_cov_parser().parse_args(argv[1:]))
        if argv and argv[0] == "table_errors":
            return table_errors_command(build_table_errors_parser().parse_args(argv[1:]))
        if argv and argv[0] == "problems":
            return problems_command(build_problems_parser().parse_args(argv[1:]))
        if argv and argv[0] == "check":
            return check_command(build_check_parser().parse_args(argv[1:]))
        if argv and argv[0] == "eval":
            return eval_command(build_eval_parser().parse_args(argv[1:]))
        if argv and argv[0] == "modelppl":
            from .modelppl import main as modelppl_main      # torch 系は測るときだけ読む
            return modelppl_main(argv[1:], prog="kolang modelppl")
        if argv and argv[0] == "show_snippet":
            return show_snippet_command(build_show_snippet_parser().parse_args(argv[1:]))
        if argv and argv[0] == "show_ebnf":
            return show_ebnf_command(build_show_ebnf_parser().parse_args(argv[1:]))
        if argv and argv[0] == "conv":
            ap = build_conv_parser()
            return convert_command(ap.parse_args(argv[1:]), ap)
        ap = build_parser()
        args = ap.parse_args(argv)
        return run(args, ap)
    except (CliError, ParseError, ValueError, KeyError, OSError) as e:
        print(f"kolang: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
