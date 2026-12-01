"""Ruby 風（rubylike）。"""

import unittest

from kolang import ast as K
from kolang.kofile import split_ko
from kolang.parser import parse
from kolang.syntax import collisions, load_syntax
from kolang.unparser import convert


class Rubylike(unittest.TestCase):
    def test_no_collisions(self):
        self.assertEqual(collisions(load_syntax("rubylike", verify=False), True), [])

    def test_text(self):
        src = "xs = [1]\nxs.append(2)\nfor _ in range(3):\n    if xs[0] == 1:\n        print(xs)\n"
        out = convert(src, "pylike", "rubylike").splitlines()
        self.assertEqual(out[1], "xs << 2")
        self.assertEqual(out[2], "3.times do")
        self.assertIn("    if xs[0] == 1", out)
        self.assertEqual(out[-1], "end")
        self.assertIn("puts(xs)", convert(src, "pylike", "rubylike"))

    def test_round_trip_with_pylike(self):
        for path in ("kolang/examples/syntax_tour.ko", "examples/gcd.ko"):
            with open(path, encoding="utf-8") as f:
                spec, code = split_ko(f.read())
            back = convert(convert(code, spec, "rubylike"), "rubylike", "pylike")
            self.assertEqual(parse(back, "pylike"), parse(code, spec))

    def test_append(self):
        self.assertEqual(parse("xs << 1", "rubylike").stmts, (K.Append(K.Var("xs"), K.Num(1)),))


if __name__ == "__main__":
    unittest.main()
