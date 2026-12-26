"""Check README asset references, SVG safety, GIF signatures and size budgets."""
import re
import struct
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
assets = ROOT / "assets"
readme = (ROOT / "README.md").read_text(encoding="utf-8-sig")
refs = re.findall(r'<img\b[^>]*src="([^"]+)"[^>]*>', readme)
assert len(refs) >= 17
for src in refs:
    assert src.startswith("assets/") and (ROOT / src).is_file(), src
for image in re.findall(r'<img\b[^>]*>', readme):
    assert 'alt="' in image, image
for p in assets.rglob("*.svg"):
    root = ET.parse(p).getroot()
    assert root.tag.endswith("}svg") and "viewBox" in root.attrib, p
    for e in root.iter():
        assert e.tag.split("}")[-1] not in {"script", "foreignObject"}, p
        assert not any(k.lower().startswith("on") or k.endswith("href") for k in e.attrib), p
for p in assets.rglob("*.gif"):
    data = p.read_bytes()
    assert data[:6] in (b"GIF89a", b"GIF87a") and data[-1:] == b";", p
    assert all(struct.unpack("<HH", data[6:10])) and len(data)<3_000_000, p
assert len(list(assets.rglob("*.gif"))) == 5
assert sum(p.stat().st_size for p in assets.rglob("*") if p.is_file()) < 10_000_000
assert re.findall(r"<h2>Module (\d+)",readme)==["01","02","03","04"]
assert "TypeScript" not in readme
print(f"Validated {len(refs)} image references, 5 GIFs, SVGs and asset budget.")
