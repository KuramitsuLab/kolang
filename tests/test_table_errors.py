import json
import os
import tempfile
import unittest

from kolang import table_errors as te
from kolang.cli import main


def rec(ok=False, msg=None, doctest=True):
    d = {"ok": ok, "passed": 0, "total": 1} if doctest else None
    return {"task_id": "HumanEval/0", "model": "m", "syntax": "pylike", "context": "5shots",
            "doctest": d, "error_message": msg}


class TableErrorsTest(unittest.TestCase):
    def test_classify(self):
        self.assertEqual(te.classify(rec(ok=True)), "ok")
        self.assertEqual(te.classify(rec(msg="ParseError: 1:1: expected x", doctest=False)), "parse")
        self.assertEqual(te.classify(rec(msg="NameError: name 'f' is not defined")), "name")
        self.assertEqual(te.classify(rec(msg="TimeoutError: 5 秒を超えた")), "timeout")
        self.assertEqual(te.classify(rec(msg="IndexError: x")), "runtime")
        self.assertEqual(te.classify(rec(msg="doctest が 1 件不一致")), "mismatch")

    def test_outputs(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "kolangeval_pylike_m.jsonl")
            with open(src, "w", encoding="utf-8") as fh:
                for r in [rec(ok=True), rec(msg="NameError: name 'f_x' is not defined"),
                          rec(msg="ParseError: 1:1: expected x", doctest=False)]:
                    fh.write(json.dumps(r) + "\n")
            out = {k: os.path.join(d, "o." + k) for k in ("csv", "tex", "png")}
            code = main(["table_errors", src, "--csv", out["csv"], "--tex", out["tex"], "--png", out["png"]])
            self.assertEqual(code, 0)
            self.assertIn("pylike / m", open(out["csv"], encoding="utf-8-sig").read())
            self.assertIn(r"\toprule", open(out["tex"], encoding="utf-8").read())
            self.assertGreater(os.path.getsize(out["png"]), 0)

    def test_tex_escape(self):
        self.assertEqual(te.tex_escape("a_b&c%"), r"a\_b\&c\%")


if __name__ == "__main__":
    unittest.main()
