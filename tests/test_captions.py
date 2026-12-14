import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from pipeline.vtt2txt import parse


class CaptionTests(unittest.TestCase):
    def convert(self, *cues):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "sample.vtt"
            path.write_text("WEBVTT\n\n" + "\n\n".join(cues), encoding="utf-8")
            return parse(path)

    def test_keep_numeric_speech_and_ignore_cue_id(self):
        self.assertEqual(self.convert("intro\n00:00:01.000 --> 00:00:02.000\n1500"),
                         "[00:01] 1500")

    def test_rolling_caption(self):
        self.assertEqual(self.convert("00:00:01.000 --> 00:00:02.000\nA &amp; B",
                                      "00:00:02.000 --> 00:00:03.000\nA &amp; B\n<c>ação</c>"),
                         "[00:01] A & B ação")

    def test_word_prefix_is_not_a_repeated_line(self):
        self.assertEqual(self.convert("00:00:01.000 --> 00:00:02.000\n10",
                                      "00:00:02.000 --> 00:00:03.000\n100"),
                         "[00:01] 10 100")
