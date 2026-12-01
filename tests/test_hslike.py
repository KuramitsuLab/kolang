"""Haskell 風（hslike）。"""

import unittest

from kolang import ast as K
from kolang.kofile import split_ko
from kolang.parser import parse
from kolang.syntax import collisions, load_syntax
from kolang.unparser import convert


class Hslike(unittest.TestCase):
    def test_no_collisions(self):
        self.assertEqual(collisions(load_syntax("hslike", verify=False), True), [])

    def test_text(self):
        src = ("def f(a):\n    return a\nxs = [1]\nxs.append(2)\nfor _ in range(3):\n"
               "    if xs[0] == 1:\n        print(f(-1))\n")
        out = convert(src, "pylike", "hslike")
        self.assertIn("f (a) = do", out)
        self.assertIn("let xs = [1]", out)
        self.assertIn("modifyIORef xs (++ [2])", out)
        self.assertIn("replicateM_ 3 $ do", out)
        self.assertIn("if xs!!(0) == 1 then do", out)
        self.assertIn("print (f (negate (1)))", out)

    def test_round_trip_with_pylike(self):
        for path in ("kolang/examples/syntax_tour.ko", "examples/gcd.ko"):
            with open(path, encoding="utf-8") as f:
                spec, code = split_ko(f.read())
            back = convert(convert(code, spec, "hslike"), "hslike", "pylike")
            self.assertEqual(parse(back, "pylike"), parse(code, spec))

    def test_operator_names(self):
        # 標準関数の名前に (+) (-) (*) (/) (**) を使う（関数呼び出しの位置では引用なしで書ける）
        src = "x = add(1, mul(2, 3))\nprint(sub(div(x, 2), pow(2, 2)))\n"
        out = convert(src, "pylike", "hslike")
        self.assertIn("let x = (+) (1, (*) (2, 3))", out)
        self.assertIn("print ((-) ((/) (x, 2), (**) (2, 2)))", out)
        self.assertEqual(parse(out, "hslike"), parse(convert(src, "pylike", "hslike"), "hslike"))
        self.assertEqual(parse(convert(out, "hslike", "pylike"), "pylike"), parse(src, "pylike"))

    def test_comment_and_neg(self):
        # `--` はコメント、符号の反転は negate (x)
        prog = parse("let x = negate (1) -- c", "hslike")
        self.assertEqual(prog.stmts[0].value, K.Neg(K.Num(1)))


if __name__ == "__main__":
    unittest.main()
