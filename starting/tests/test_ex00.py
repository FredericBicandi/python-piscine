import unittest
from starting.tests.helpers import run


class TestHello(unittest.TestCase):
    def test_output(self):
        lines = run("ex00/Hello.py").splitlines()
        self.assertEqual(lines[0], "['Hello', 'World!']")
        self.assertEqual(lines[1], "('Hello', 'Lebanon!')")
        self.assertIn(lines[2], ("{'Hello', 'Beirut!'}",
                                 "{'Beirut!', 'Hello'}"))
        self.assertEqual(lines[3], "{'Hello': '42Beirut!'}")


if __name__ == "__main__":
    unittest.main()
