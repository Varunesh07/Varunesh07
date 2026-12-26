"""Keep supplied GIFs byte-for-byte when already within the quality budget."""
from pathlib import Path
from PIL import Image
import shutil

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "Infinite Machine Factory Animation (1.5x).gif": "hero/infinite-machine.gif",
    "KidSure Hospital Discovery Animation (1.5x).gif": "modules/kidsure.gif",
    "MaathirAI Prescription Pipeline Animation (1.5x).gif": "modules/maathirai.gif",
    "ForensIQ Steampunk Analysis Pipeline (1.5x).gif": "modules/forensiq.gif",
    "SurgeMap Forecast Lab Animation (1.5x).gif": "modules/surgemap.gif",
}
rows = ["# Asset report", "", "All supplied GIFs already meet the size budget. Their original dimensions, frame timing, palette and loop sequence are preserved to avoid introducing visual degradation.", "", "| Asset | Pixels | Frames | Original bytes | Delivered bytes |", "|---|---:|---:|---:|---:|"]
for name, relative in FILES.items():
    source = ROOT / name
    target = ROOT / "assets" / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        if image.format != "GIF" or image.n_frames < 2 or image.info.get("loop") != 0:
            raise ValueError(f"Expected looping GIF: {name}")
        if source.stat().st_size > 3_000_000:
            raise ValueError(f"Source requires manual quality review: {name}")
        for frame in range(image.n_frames):
            image.seek(frame)
            image.load()
        shutil.copyfile(source, target)
        rows.append(f"| {relative} | {image.width} × {image.height} | {image.n_frames} | {source.stat().st_size:,} | {target.stat().st_size:,} |")
total = sum(p.stat().st_size for p in (ROOT / "assets").rglob("*") if p.is_file())
rows += ["", f"Total delivered asset payload at validation: {total:,} bytes. The hero has only four frames and KidSure is square; the supplied timing and crop are retained. The connector and equipment illustrations are original lightweight SVGs."]
(ROOT / "docs/ASSET_REPORT.md").write_text("\n".join(rows)+"\n", encoding="utf-8")
