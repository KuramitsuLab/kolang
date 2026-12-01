"""文言（wenyanlike）。"""

import unittest

from kolang import ast as K
from kolang.kofile import split_ko
from kolang.parser import parse
from kolang.syntax import collisions, load_syntax
from kolang.unparser import convert


class Wenyanlike(unittest.TestCase):
    def test_no_collisions(self):
        self.assertEqual(collisions(load_syntax("wenyanlike", verify=False), True), [])

    def test_text(self):
        src = ("def f(a):\n    return a\nxs = [1]\nxs.append(2)\nfor _ in range(3):\n"
               "    if xs[0] == 1:\n        print(f(-1))\n")
        out = convert(src, "pylike", "wenyanlike")
        self.assertIn("吾有一術名之曰f欲行是術必先得a乃行是術曰。", out)
        self.assertIn("昔之xs者今〔1〕是矣。", out)
        self.assertIn("充xs以2。", out)
        self.assertIn("為是3遍。", out)
        self.assertIn("若xs之〔0〕等於1者。", out)
        self.assertIn("施書於「施f於「負1」」。", out)
        self.assertEqual(out.splitlines()[-1], "也。")

    def test_round_trip_with_pylike(self):
        for path in ("kolang/examples/syntax_tour.ko", "examples/gcd.ko"):
            with open(path, encoding="utf-8") as f:
                spec, code = split_ko(f.read())
            back = convert(convert(code, spec, "wenyanlike"), "wenyanlike", "pylike")
            self.assertEqual(parse(back, "pylike"), parse(code, spec))

    def test_comment(self):
        prog = parse("批曰。「「 注 」」昔之x者今1是矣。", "wenyanlike")
        self.assertEqual(prog.stmts[0], K.Assign(K.Var("x"), K.Num(1)))


if __name__ == "__main__":
    unittest.main()
