"""ドイツ語版（delike）。"""

import unittest

from kolang import ast as K
from kolang.kofile import split_ko
from kolang.parser import parse
from kolang.syntax import collisions, load_syntax
from kolang.unparser import convert


class Delike(unittest.TestCase):
    def test_no_collisions(self):
        self.assertEqual(collisions(load_syntax("delike", verify=False), True), [])

    def test_text(self):
        src = "x = 1\nxs.append(x)\nif x == 1:\n    print(len(xs))\nelse:\n    x += 1\n"
        out = convert(src, "pylike", "delike")
        self.assertEqual(out.splitlines()[0], "setze x auf 1")
        self.assertEqual(out.splitlines()[1], "füge x zu xs hinzu")
        self.assertIn("wenn x gleich 1 ist:", out)
        self.assertIn("zeige(länge(xs))", out)
        self.assertIn("erhöhe x", out)

    def test_round_trip_with_pylike(self):
        for path in ("kolang/examples/syntax_tour.ko", "examples/gcd.ko"):
            with open(path, encoding="utf-8") as f:
                spec, code = split_ko(f.read())
            back = convert(convert(code, spec, "delike"), "delike", "pylike")
            self.assertEqual(parse(back, "pylike"), parse(code, spec))

    def test_return(self):
        tree = parse("definiere f(a):\n    gib a zurück\n", "delike")
        self.assertEqual(tree.stmts[0].body.stmts, (K.Return(K.Var("a")),))


if __name__ == "__main__":
    unittest.main()
