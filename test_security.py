"""Exercise the local demo with temporary values and simulated terminal input."""

import io
import os
import secrets
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import security_test as demo


class DemoTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, {}, clear=True)
        env.start()
        self.addCleanup(env.stop)
        self.value = secrets.token_hex(16)
        os.environ["ADMIN_PASSWORD"] = self.value

    def test_exact_match(self):
        self.assertTrue(demo.verify_password(self.value))

    def test_wrong_value(self):
        self.assertFalse(demo.verify_password(self.value + "x"))

    def test_missing_configuration(self):
        del os.environ["ADMIN_PASSWORD"]
        self.assertFalse(demo.verify_password(""))

    def test_blank_configuration(self):
        for blank in ("", " ", "\t"):
            with self.subTest(blank=blank):
                os.environ["ADMIN_PASSWORD"] = blank
                self.assertFalse(demo.verify_password(blank))

    def test_unicode_and_surrounding_spaces_are_preserved(self):
        sample = " ç" + self.value + " "
        os.environ["ADMIN_PASSWORD"] = sample
        self.assertTrue(demo.verify_password(sample))
        self.assertFalse(demo.verify_password(sample.strip()))

    def test_cli_does_not_prompt_without_configuration(self):
        del os.environ["ADMIN_PASSWORD"]
        with patch.object(demo, "getpass") as prompt, redirect_stdout(io.StringIO()):
            self.assertEqual(demo.main(), 2)
            prompt.assert_not_called()

    def test_cli_preserves_configuration_and_prints_only_outcome(self):
        for entered, code, message in (
            (self.value, 0, "Access Granted"),
            (self.value + "x", 1, "Access Denied"),
        ):
            with self.subTest(code=code), patch.object(demo, "getpass", return_value=entered):
                with redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(demo.main(), code)
                self.assertEqual(output.getvalue().strip(), message)
                self.assertEqual(os.environ["ADMIN_PASSWORD"], self.value)

    def test_cancelled_prompt(self):
        with patch.object(demo, "getpass", side_effect=EOFError), redirect_stdout(io.StringIO()):
            self.assertEqual(demo.main(), 2)


if __name__ == "__main__":
    unittest.main()
