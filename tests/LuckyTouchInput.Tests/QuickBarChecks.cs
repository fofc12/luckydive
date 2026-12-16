using System;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Windows.Forms;
using Lucky.TouchInput;

internal static partial class Program
{
    private static void CheckQuickBar(string[] args)
    {
        var scratch = Directory.CreateTempSubdirectory("lti-dock-");
        try { ExerciseDock(args, scratch); }
        finally { scratch.Delete(true); }
    }

    private static void ExerciseDock(string[] args, DirectoryInfo scratch)
    {
        string settings = Path.Combine(scratch.FullName, "settings.ini");
        string phrases = Path.Combine(scratch.FullName, "phrases.txt");
        var fresh = UserPreferences.Load(settings, null);
        Check("fresh dock", true, fresh.StartView == StartupView.Dock);
        Check("fresh mode cannot resize", true, fresh.Mode == KeyboardMode.Floating);
        fresh.StartView = StartupView.Tray;
        fresh.DockLeft = true;
        fresh.Mode = KeyboardMode.FollowForeground;
        fresh.Save(settings);
        var restored = UserPreferences.Load(settings, null);
        Check("preserve explicit startup and side", true, restored.StartView == StartupView.Tray && restored.DockLeft);
        Check("preserve chosen mode", true, restored.Mode == KeyboardMode.FollowForeground);
        Check("previous profile gets a dock", true, UserPreferences.Parse(
            new[] { "SchemaVersion=2", "Mode=FollowForeground" }, false).StartView == StartupView.Dock);
        foreach (var startup in Enum.GetValues<StartupView>())
        {
            var prefs = new UserPreferences { Mode = KeyboardMode.Floating, StartView = startup };
            using var form = new KeyboardForm(prefs, false) { Opacity = 0 };
            form.ApplyStartupView();
            form.Show();
            var dock = form.Controls.OfType<QuickBar>().Single();
            void Press(string name) => Descendants(form).OfType<Button>().Single(
                b => b.Visible && b.Text == name).PerformClick();
            Check("tray retains a discoverable window", true, form.IsHandleCreated);
            Check("initial visibility", startup != StartupView.Tray, form.Visible);
            Check("initial dock", startup == StartupView.Dock, dock.Visible);
            if (startup == StartupView.Tray) form.ShowDock();
            if (startup != StartupView.Keyboard) Press("键盘");
            Check("full keyboard has no dock clipping", true, !dock.Visible && form.Region == null);
            Press("—");
            Check("single tap collapses", true, dock.Visible && form.Region != null);
            Press("隐藏");
            Check("no automatic reappearance after hiding", false, form.Visible);
            form.ShowDock();
            Check("lightweight return", true, dock.Visible && dock.PhraseCount == 0);
            form.Hide();
        }
        foreach (var work in new[] { new Rectangle(-1280, 0, 1280, 752), new Rectangle(0, 0, 480, 800) })
        foreach (int dpi in new[] { 96, 144, 192 })
        foreach (bool left in new[] { false, true })
        {
            var pill = LayoutPolicy.DockBounds(work, dpi, 0, left);
            var row = LayoutPolicy.DockBounds(work, dpi, 4, left);
            Check("dock and phrases inside", true, work.Contains(pill) && work.Contains(row));
            Check("same edge", left ? pill.Left : pill.Right, left ? row.Left : row.Right);
        }

        string draft = "";
        bool expanded = false, hidden = false;
        using var host = new Form { Opacity = 0, ShowInTaskbar = false, FormBorderStyle = FormBorderStyle.None };
        using var bar = new QuickBar(() => expanded = true, () => hidden = true, s => draft = s,
            () => { }, phrases);
        host.Controls.Add(bar);
        host.Show();
        void Tap(string name) => bar.Controls.OfType<Button>().Single(b => b.Text == name).PerformClick();
        void Draw(string file)
        {
            host.ClientSize = LayoutPolicy.DockBounds(new Rectangle(0, 0, 1920, 1040), 192,
                bar.PhraseCount, false).Size;
            LayoutTree(host);
            foreach (Button key in bar.Controls.OfType<Button>())
            {
                Check("dock button reachable", true, bar.ClientRectangle.Contains(key.Bounds) && key.Height >= 44);
                Check("dock label fits " + key.Text, true,
                    TextRenderer.MeasureText(key.Text, key.Font).Width <= key.Width);
            }
            if (args.Length != 2 || args[0] != "--render-directory") return;
            Directory.CreateDirectory(args[1]);
            using var image = new Bitmap(bar.Width, bar.Height);
            // DrawToBitmap on a whole panel ignores child HWND regions. Render the
            // actual buttons individually through the same masks as the live dock.
            using var graphics = Graphics.FromImage(image);
            using var shape = QuickBar.WindowShape(bar.Size);
            using var background = new SolidBrush(bar.BackColor);
            graphics.FillRegion(background, shape);
            foreach (Button button in bar.Controls.OfType<Button>())
            {
                using var face = new Bitmap(button.Width, button.Height);
                button.DrawToBitmap(face, button.ClientRectangle);
                var state = graphics.Save();
                graphics.TranslateTransform(button.Left, button.Top);
                graphics.SetClip(button.Region, System.Drawing.Drawing2D.CombineMode.Intersect);
                graphics.DrawImageUnscaled(face, Point.Empty);
                graphics.Restore(state);
            }
            image.Save(Path.Combine(args[1], file + ".png"));
        }
        Draw("touch-dock");
        Tap("键盘");
        Tap("隐藏");
        Check("keyboard and hide are separate actions", true, expanded && hidden && draft == "");
        Tap("短语");
        Draw("touch-phrases");
        Tap("先看方案");
        Check("insert a draft", true, draft == "请先给我一个可执行的方案，等我确认后再动手。");
        Tap("返回");
        Check("return to compact", 0, bar.PhraseCount);
        File.WriteAllLines(phrases, new[] { "# Example", "复核=检查 x=y。", "复核=重复", "空=", "错误=控制\t字符" });
        Tap("短语");
        Check("ignore invalid lines and duplicates", 1, bar.PhraseCount);
        Tap("复核");
        Check("reread local phrases", true, draft == "检查 x=y。");
        bar.ShowHint("请先点选输入框");
        Tap("请先点选输入框 · 返回");
        Check("recover after missing target", 0, bar.PhraseCount);
        File.WriteAllText(phrases, "甲=1\n乙=2\n丙=3\n丁=4\n戊=5");
        Check("read up to four", true, Phrases.Read(phrases).Last().Text == "4");
        File.WriteAllText(phrases, new string('#', 16384) + "\n一=1");
        Check("ignore oversized file", true, Phrases.Read(phrases) == Phrases.Defaults);
        host.Hide();
    }
}
