"""Smalltalk 風（smalltalklike）。"""

import unittest

from kolang import ast as K
from kolang.kofile import split_ko
from kolang.parser import parse
from kolang.syntax import collisions, load_syntax
from kolang.unparser import convert


class Smalltalklike(unittest.TestCase):
    def test_no_collisions(self):
        self.assertEqual(collisions(load_syntax("smalltalklike", verify=False), True), [])

    def test_text(self):
        src = ("def f(a, b):\n    return a\nxs = [1]\nxs.append(2)\nfor _ in range(3):\n"
               "    if xs[0] == 1:\n        print(f(-1, 2))\n    else:\n        break\n")
        out = convert(src, "pylike", "smalltalklike")
        self.assertIn("f: a with: b [", out)
        self.assertIn("xs := {1}.", out)
        self.assertIn("xs add: 2.", out)
        self.assertIn("3 timesRepeat: [", out)
        self.assertIn("(xs at: 0) = 1 ifTrue: [", out)
        self.assertIn("] ifFalse: [", out)
        self.assertIn("(Transcript print: (f: 1 negated with: 2)).", out)
        self.assertIn("^a.", out)

    def test_round_trip_with_pylike(self):
        for path in ("kolang/examples/syntax_tour.ko", "examples/gcd.ko"):
            with open(path, encoding="utf-8") as f:
                spec, code = split_ko(f.read())
            code = code.replace('"', "'")     # コメントの記号 " を本文に含められない
            back = convert(convert(code, spec, "smalltalklike"), "smalltalklike", "pylike")
            self.assertEqual(parse(back, "pylike"), parse(code, spec))

    def test_comment_and_assign(self):
        prog = parse('"c" x := 1.', "smalltalklike")
        self.assertEqual(prog.stmts[0], K.Assign(K.Var("x"), K.Num(1)))


if __name__ == "__main__":
    unittest.main()
