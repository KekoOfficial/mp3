import unittest
from pathlib import Path
from core.organizer import organize_file
from core.extractor import extract_info
import tempfile

class TestDownloadAndOrganizer(unittest.TestCase):

    def test_organizer_video(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            temp_file = Path(tmpdir) / "test_song.mp3"
            temp_file.touch()

            dest = organize_file(temp_file, category="video")
            self.assertTrue(dest.exists())
            self.assertEqual(dest.parent.name, "unico")
            # Clean up the organized file
            if dest.exists():
                dest.unlink()

    def test_organizer_playlist(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            temp_file = Path(tmpdir) / "test_playlist_song.mp3"
            temp_file.touch()

            dest = organize_file(temp_file, category="playlist", parent_name="My Cool Playlist")
            self.assertTrue(dest.exists())
            self.assertEqual(dest.parent.name, "My Cool Playlist")
            self.assertEqual(dest.parent.parent.name, "listas")
            # Clean up organized file/folder
            if dest.exists():
                dest.unlink()
                dest.parent.rmdir()

    def test_extractor_invalid_url(self):
        with self.assertRaises(Exception):
            extract_info("https://invalid-url-that-does-not-exist-12345.com")

if __name__ == "__main__":
    unittest.main()
