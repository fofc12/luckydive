using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Text;

namespace Lucky.TouchInput
{
    // Dive and Touch read the same optional file, without either program running the other.
    internal static class Phrases
    {
        internal static readonly string FilePath = Path.Combine(
            Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
            "LuckyDive", "phrases.txt");

        internal static readonly (string Name, string Text)[] Defaults =
        {
            ("先看方案", "请先给我一个可执行的方案，等我确认后再动手。"),
            ("继续", "请继续上一步，完成后告诉我结果。"),
            ("查遗漏", "请检查有没有遗漏的要求、风险和需要验证的地方。"),
            ("做总结", "请总结已完成的工作、待解决的问题和下一步。"),
        };

        internal static void OpenEditor()
        {
            Directory.CreateDirectory(Path.GetDirectoryName(FilePath));
            if (!File.Exists(FilePath))
            {
                using var stream = new FileStream(FilePath, FileMode.CreateNew, FileAccess.Write);
                using var writer = new StreamWriter(stream, new UTF8Encoding(true));
                writer.WriteLine("# LuckyDive · 每行 名称=正文，前四条有效。名称 1–6 个汉字或字母数字；正文最多 500 字，限单行。");
                foreach (var phrase in Defaults) writer.WriteLine($"{phrase.Name}={phrase.Text}");
            }
            var editor = new ProcessStartInfo(Path.Combine(Environment.SystemDirectory, "notepad.exe"));
            editor.ArgumentList.Add(FilePath);
            Process.Start(editor)?.Dispose();
        }

        internal static (string Name, string Text)[] Read(string path)
        {
            try
            {
                if (!File.Exists(path) || new FileInfo(path).Length > 16384) return Defaults;
                var rows = new List<(string Name, string Text)>();
                foreach (string line in File.ReadLines(path, new UTF8Encoding(false, true)))
                {
                    if (line.TrimStart().StartsWith('#')) continue;
                    int split = line.IndexOf('=');
                    if (split < 1) continue;
                    string name = line[..split].Trim();
                    string text = line[(split + 1)..].Trim();
                    if (name.Length is < 1 or > 6 || text.Length is < 1 or > 500 ||
                        !name.All(Char.IsLetterOrDigit) || rows.Any(row => row.Name == name) ||
                        text.Any(c => Char.IsControl(c) || c == '\u2028' || c == '\u2029')) continue;
                    rows.Add((name, text));
                    if (rows.Count == 4) break;
                }
                if (rows.Count > 0) return rows.ToArray();
            }
            catch (Exception e) when (e is IOException or UnauthorizedAccessException or DecoderFallbackException)
            {
                // Optional file being edited or unavailable: keep the built-ins usable.
            }
            return Defaults;
        }
    }
}
