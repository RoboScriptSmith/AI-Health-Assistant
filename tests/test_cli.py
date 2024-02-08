import io
import json
import unittest
from contextlib import redirect_stdout

from cli import main


class TestCLI(unittest.TestCase):
    def test_datasets_evaluate_and_predict(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["datasets"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["parkinsons"]["rows"], 195)

        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            rc2 = main(["evaluate"])
        self.assertEqual(rc2, 0)
        self.assertIn("diabetes", json.loads(buf2.getvalue()))


if __name__ == "__main__":
    unittest.main()
