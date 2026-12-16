using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Windows.Forms;

namespace Lucky.TouchInput
{
    internal sealed class QuickBar : Panel
    {
        private readonly Action openKeyboard;
        private readonly Action hideToTray;
        private readonly Action<string> insert;
        private readonly Action resize;
        private readonly string phrasePath;
        internal int PhraseCount { get; private set; }

        internal QuickBar(Action openKeyboard, Action hideToTray, Action<string> insert,
            Action resize, string phrasePath)
        {
            this.openKeyboard = openKeyboard;
            this.hideToTray = hideToTray;
            this.insert = insert;
            this.resize = resize;
            this.phrasePath = phrasePath;
            DoubleBuffered = true;
            BackColor = Color.FromArgb(22, 35, 51);
            Dock = DockStyle.Fill;
            Build(false);
        }

        internal static Region WindowShape(Size size)
        {
            float radius = Math.Max(1, Math.Min(size.Width, size.Height) / 4);
            using var path = new GraphicsPath();
            path.AddRoundedRectangle(new RectangleF(PointF.Empty, size), new SizeF(radius, radius));
            return new Region(path);
        }

        internal void ResetBar()
        {
            if (PhraseCount != 0) Build(false);
        }

        internal void ShowHint(string message)
        {
            while (Controls.Count != 0) Controls[0].Dispose();
            Add(message + " · 返回", ResetBar, true);
        }

        private void Build(bool showPhrases)
        {
            SuspendLayout();
            while (Controls.Count != 0) Controls[0].Dispose();
            PhraseCount = 0;
            if (showPhrases)
            {
                var phrases = Phrases.Read(phrasePath);
                PhraseCount = phrases.Length;
                foreach (var phrase in phrases)
                    Add(phrase.Name, () => insert(phrase.Text));
                Add("返回", ResetBar, true);
            }
            else
            {
                Add("短语", () => Build(true), true);
                Add("键盘", openKeyboard);
                Add("隐藏", hideToTray);
            }
            ResumeLayout(true);
            if (Parent != null) resize();
        }

        private void Add(string text, Action action, bool accent = false)
        {
            var button = new RoundedButton { Text = text, Cursor = Cursors.Hand };
            button.NormalColor = accent ? Color.FromArgb(131, 233, 206) : Color.FromArgb(42, 59, 79);
            button.PressedColor = accent ? Color.FromArgb(96, 201, 181) : Color.FromArgb(59, 83, 108);
            button.BackColor = button.NormalColor;
            button.FlatAppearance.MouseOverBackColor = button.PressedColor;
            button.ForeColor = accent ? Color.FromArgb(14, 51, 56) : Color.FromArgb(239, 246, 255);
            button.Click += delegate { action(); };
            Controls.Add(button);
        }

        protected override void OnLayout(LayoutEventArgs e)
        {
            base.OnLayout(e);
            int count = Controls.Count;
            if (count == 0) return;
            int gap = Math.Max(2, Height / 10);
            int available = Math.Max(count, Width - (count + 1) * gap);
            int back = Math.Min(available / count, Height);
            int x = gap;
            for (int i = 0; i < count; i++)
            {
                int width = i == count - 1 ? available :
                    PhraseCount == 0 ? available / (count - i) : (available - back) / (count - i - 1);
                Controls[i].Bounds = new Rectangle(x, gap, width, Math.Max(1, Height - 2 * gap));
                x += width + gap;
                available -= width;
            }
        }
    }
}
