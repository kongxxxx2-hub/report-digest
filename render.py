#!/usr/bin/env python3
"""
Report Digest → PNG 渲染器
用法: python3 render.py input.md output.png [--width 900]
"""

import argparse
import re
import sys
import tempfile
from pathlib import Path

try:
    import markdown
except ImportError:
    sys.exit("Missing dependency: pip install markdown")

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("Missing dependency: pip install playwright && playwright install chromium")


HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC",
               "Microsoft YaHei", "Helvetica Neue", Arial, sans-serif;
  background: linear-gradient(165deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  color: #e0e0e0;
  max-width: 900px;
  margin: 0 auto;
  padding: 48px 44px 40px;
  line-height: 1.85;
  font-size: 15px;
  -webkit-font-smoothing: antialiased;
}

/* ── 顶部装饰条 ── */
body::before {
  content: "";
  display: block;
  height: 3px;
  background: linear-gradient(90deg, #e8564a, #ffd700, #00d4aa);
  margin: -48px -44px 28px;
  border-radius: 2px 2px 0 0;
}

/* ── 来源横幅（第一个 blockquote） ── */
body > blockquote:first-child {
  background: rgba(232, 86, 74, 0.08);
  border-left: 4px solid #e8564a;
  padding: 14px 20px;
  margin: 0 0 24px;
  border-radius: 0 6px 6px 0;
  font-size: 13.5px;
  line-height: 1.75;
  color: #d4956a;
}

body > blockquote:first-child p {
  margin: 0;
}

/* ── 标题 h1 ── */
h1 {
  color: #e8564a;
  font-size: 23px;
  font-weight: 700;
  border-bottom: 2px solid rgba(232, 86, 74, 0.4);
  padding-bottom: 12px;
  margin: 0 0 28px;
  letter-spacing: 0.3px;
}

/* ── 章节标题 h2 ── */
h2 {
  color: #00d4aa;
  font-size: 18px;
  font-weight: 600;
  margin: 30px 0 14px;
  padding-left: 12px;
  border-left: 3px solid #00d4aa;
}

/* ── 问题标题 h3 ── */
h3 {
  color: #ffd700;
  font-size: 16px;
  font-weight: 600;
  margin: 24px 0 10px;
}

/* ── 段落 ── */
p {
  margin: 8px 0;
  text-align: justify;
}

/* ── 列表 ── */
ul, ol {
  margin: 6px 0;
  padding-left: 22px;
}

li {
  margin: 5px 0;
  line-height: 1.8;
}

li > ul, li > ol {
  margin: 3px 0;
}

/* ── 加粗 = 金色高亮 ── */
strong {
  color: #ffd700;
  font-weight: 600;
}

/* ── 斜体 ── */
em {
  color: #a0d2db;
  font-style: normal;
}

/* ── 行内代码 ── */
code {
  background: rgba(255, 215, 0, 0.1);
  color: #ffd700;
  padding: 1px 5px;
  border-radius: 3px;
  font-family: inherit;
  font-size: 0.93em;
  font-weight: 500;
}

/* ── 降维打击引用框（非首个 blockquote） ── */
blockquote {
  background: rgba(232, 86, 74, 0.07);
  border-left: 4px solid #d4956a;
  padding: 12px 18px;
  margin: 14px 0;
  border-radius: 0 6px 6px 0;
  font-size: 14.5px;
  line-height: 1.75;
  color: #d4956a;
}

blockquote p {
  margin: 3px 0;
  color: #d4956a;
}

blockquote strong {
  color: #ffd700;
}

/* ── 分割线 ── */
hr {
  border: none;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.25), transparent);
  margin: 24px 0;
}

/* ── 页脚元数据（最后一个 p，hr 之后） ── */
hr + p {
  font-size: 12.5px;
  color: rgba(255, 215, 0, 0.4);
  text-align: center;
  margin-top: 8px;
  letter-spacing: 0.2px;
}

/* ── 底部署名 ── */
.footer {
  margin-top: 28px;
  padding-top: 12px;
  text-align: right;
  font-size: 11.5px;
  color: rgba(255, 215, 0, 0.3);
  letter-spacing: 0.3px;
}
</style>
</head>
<body>
{{CONTENT}}
<div class="footer">Report Digest &middot; Powered by ClawdBot</div>
</body>
</html>
"""


def md_to_html(md_text: str) -> str:
    """Convert Markdown to HTML."""
    body = markdown.markdown(
        md_text,
        extensions=["extra", "sane_lists", "smarty"],
        output_format="html",
    )
    return HTML_TEMPLATE.replace("{{CONTENT}}", body)


def render(md_path: str, out_path: str, width: int = 900) -> str:
    md_text = Path(md_path).read_text(encoding="utf-8")
    full_html = md_to_html(md_text)

    with tempfile.NamedTemporaryFile(suffix=".html", delete=False, mode="w", encoding="utf-8") as f:
        f.write(full_html)
        html_path = f.name

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": 800})
        page.goto(f"file://{html_path}")
        page.wait_for_timeout(300)
        content_height = page.evaluate("document.body.scrollHeight")
        page.set_viewport_size({"width": width, "height": content_height})
        page.wait_for_timeout(100)
        page.screenshot(path=out_path, full_page=True)
        browser.close()

    Path(html_path).unlink(missing_ok=True)
    return out_path


def main():
    parser = argparse.ArgumentParser(description="Report Digest → PNG renderer")
    parser.add_argument("input", help="Input Markdown file")
    parser.add_argument("output", help="Output PNG file")
    parser.add_argument("--width", type=int, default=900, help="Viewport width (default: 900)")
    args = parser.parse_args()

    out = render(args.input, args.output, args.width)
    print(out)


if __name__ == "__main__":
    main()
