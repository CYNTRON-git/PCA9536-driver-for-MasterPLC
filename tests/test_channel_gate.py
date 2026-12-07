"""Offline checks for false-green ELF and optimized-Python qualification."""
import os
from pathlib import Path
import subprocess
import sys
import unittest

CHECK = Path(__file__).with_name("check_channels.py")


class QualificationTests(unittest.TestCase):
    def test_optimized_python_must_not_qualify(self):
        r = subprocess.run([sys.executable, "-O", str(CHECK), "absent1", "absent2"],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("without -O", r.stderr)
        self.assertNotIn("PASS_STATIC", r.stdout)

    @unittest.skipUnless(sys.platform.startswith("linux") and
                         os.uname().machine in ("x86_64", "aarch64"),
                         "requires a non-ARM32 Linux ELF")
    def test_host_interpreter_is_not_an_arm32_plugin(self):
        r = subprocess.run([sys.executable, str(CHECK), sys.executable, sys.executable],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("expected ELF32", r.stderr)
        self.assertNotIn("PASS_STATIC", r.stdout)


if __name__ == "__main__":
    unittest.main()
