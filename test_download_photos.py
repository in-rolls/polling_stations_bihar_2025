"""Offline checks for retries and output identity."""

import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from download_photos import download_file


@patch("download_photos.time.sleep")
@patch("download_photos.subprocess.run")
class DownloadTests(unittest.TestCase):
    def test_failed_write_is_not_a_completed_photo(self, run, sleep):
        def interrupt(cmd, **kwargs):
            Path(cmd[cmd.index("-O") + 1]).write_bytes(b"partial")
            raise subprocess.TimeoutExpired(cmd, 90)

        with TemporaryDirectory() as directory:
            path = Path(directory) / "photo.jpg"
            run.side_effect = interrupt
            self.assertEqual(download_file("one", path, max_retries=1), "error")
            self.assertFalse(path.exists())
            self.assertEqual(list(path.parent.iterdir()), [])

    def test_empty_file_is_retried_and_existing_content_is_kept(self, run, sleep):
        def save(cmd, **kwargs):
            destination = Path(cmd[cmd.index("-O") + 1])
            self.assertFalse(destination.exists())
            destination.write_bytes(b"image")
            return subprocess.CompletedProcess(cmd, 0)

        with TemporaryDirectory() as directory:
            path = Path(directory) / "photo.jpg"
            path.touch()
            run.side_effect = save
            self.assertEqual(download_file("one", path), "success")
            self.assertEqual(download_file("one", path), "skipped")
            self.assertEqual(path.read_bytes(), b"image")
            run.assert_called_once()
