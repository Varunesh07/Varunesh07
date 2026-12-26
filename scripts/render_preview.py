from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
content = (ROOT / "README.md").read_text(encoding="utf-8-sig")
# README uses GitHub-compatible HTML throughout; preview only adds local theme styles.
css = """
*{box-sizing:border-box}body{margin:0;padding:24px 12px;background:#0d1117;color:#e6edf3;font:16px/1.5 -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}
main{max-width:960px;margin:auto;border:1px solid #30363d;border-radius:6px;padding:32px;background:#0d1117}
a{color:#58a6ff;text-decoration:none}a:hover{text-decoration:underline}img{max-width:100%;height:auto;vertical-align:middle}
h2{font-size:24px;font-weight:600;margin:24px 0 16px;padding-bottom:8px;border-bottom:1px solid #30363d}
p{margin:0 0 16px}table{border-collapse:collapse;width:100%;margin:0 0 16px}td{border:1px solid #30363d;padding:12px;vertical-align:middle}
ul{padding-left:23px;margin:10px 0}sub{font-size:85%;vertical-align:baseline}
@media(max-width:600px){body{padding:8px;max-width:390px}main{padding:12px;min-width:0}table{table-layout:fixed}h2{font-size:20px}td{padding:6px;font-size:13px;overflow-wrap:anywhere}ul{padding-left:15px}sub{font-size:11px}}
"""
light = "body,main{background:#fff;color:#24292f}main,td,h2{border-color:#d0d7de}a{color:#0969da}"
for theme in ("dark", "light"):
    style = css + (light if theme == "light" else "")
    html = f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>Infinite Machine — {theme} local preview</title><base href='../../'><style>{style}</style></head><body><main>{content}</main></body></html>"
    (ROOT / "docs" / "preview" / f"{theme}.html").write_text(html, encoding="utf-8")

