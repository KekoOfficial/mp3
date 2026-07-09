import unittest
from pathlib import Path
import tempfile
import os
from core.converter import convert_to_mp3

class TestConverter(unittest.TestCase):

    def test_convert_to_mp3_non_existent(self):
        with self.assertRaises(FileNotFoundError):
            convert_to_mp3(Path("non_existent_file.wav"))

    def test_convert_to_mp3_real(self):
        # Create a tiny wave/audio-like file using ffmpeg for testing or a mock file?
        # Let's create an actual 1-second silent audio file to verify real conversion.
        with tempfile.TemporaryDirectory() as tmpdir:
            dummy_input = Path(tmpdir) / "dummy.wav"
            # generate small audio file
            os.system(f"ffmpeg -f lavfi -i anullsrc=r=44100:cl=mono -t 1 -y {dummy_input} >/dev/null 2>&1")

            if dummy_input.exists():
                output = convert_to_mp3(dummy_input, output_quality="128", metadata={"title": "Test Title", "artist": "Test Artist"})
                self.assertTrue(output.exists())
                self.assertEqual(output.suffix, ".mp3")
                # original wav should be removed
                self.assertFalse(dummy_input.exists())
            else:
                self.skipTest("Failed to generate dummy audio file using ffmpeg")

if __name__ == "__main__":
    unittest.main()
