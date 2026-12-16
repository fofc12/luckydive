"""Run with the installed Python. No model, network or user files needed."""
import tempfile
import unittest
from pathlib import Path

from phrases import DEFAULTS, create_example, expand_draft, load_phrases


class PhrasesTest(unittest.TestCase):
    def test_whole_utterance_only(self):
        for name, value in DEFAULTS.items():
            for prefix in ("短语", "短语，", "短语：", "短语, "):
                self.assertEqual(expand_draft(prefix + name + "。", DEFAULTS), value)
        for text in ("继续", "短语，继续吗", "短语继续？", "修改短语继续", "短语，别的"):
            self.assertEqual(expand_draft(text, DEFAULTS), text)

    def test_editor_preserves_custom_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "phrases.txt"
            self.assertEqual(load_phrases(path), DEFAULTS)
            create_example(path)
            self.assertEqual(load_phrases(path), DEFAULTS)
            path.write_text("# Example\n复核=检查 x=y。\n复核=重复\n空=\n错误=控制\t字符\n", encoding="utf-8")
            create_example(path)
            self.assertEqual(load_phrases(path), {"复核": "检查 x=y。"})
            path.write_text("一=1\n二=2\n三=3\n四=4\n五=5", encoding="utf-8")
            self.assertEqual(list(load_phrases(path)), list("一二三四"))

    def test_shared_file_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "phrases.txt"
            value = "🙂" * 250
            path.write_text("六个字的短语=" + value + "\r\n太长=" + value + "a\r\n"
                            "含 空 格=no\r\n空白=\r\n", encoding="utf-8-sig")
            self.assertEqual(load_phrases(path), {"六个字的短语": value})
            path.write_bytes(b"\xff\xff\xfe")
            self.assertEqual(load_phrases(path), DEFAULTS)
            path.write_text("#" * 16384 + "\n甲=1", encoding="utf-8")
            self.assertEqual(load_phrases(path), DEFAULTS)


if __name__ == "__main__":
    unittest.main()
