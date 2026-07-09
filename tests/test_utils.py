import unittest
from pathlib import Path
from core.utils import sanitize_filename, check_ffmpeg

class TestUtils(unittest.TestCase):

    def test_sanitize_filename(self):
        self.assertEqual(sanitize_filename("hello/world?"), "helloworld")
        self.assertEqual(sanitize_filename("Normal Title 123"), "Normal Title 123")
        self.assertEqual(sanitize_filename('A: B* C" D'), "A B C D")
        self.assertEqual(sanitize_filename("...dots..."), "dots")
        self.assertEqual(sanitize_filename(""), "unnamed")

    def test_check_ffmpeg(self):
        # We installed FFmpeg, so this should return True in our container environment
        self.assertTrue(check_ffmpeg())

if __name__ == "__main__":
    unittest.main()
