import tempfile
import unittest
from pathlib import Path

from align_lyrics import read_lines


class LyricSectionTests(unittest.TestCase):
    def test_arabic_section_labels_are_not_timed(self):
        with tempfile.TemporaryDirectory() as folder:
            sheet = Path(folder) / 'lyrics.txt'
            sheet.write_text('مقدمة:\nمقطع ٢\nكورس 2:\nلازمة\nخاتمة\nمقدمة الأغنية جميلة\nChorus:\nHello\n', encoding='utf-8')
            self.assertEqual(read_lines(sheet), ['مقدمة الأغنية جميلة', 'Hello'])
