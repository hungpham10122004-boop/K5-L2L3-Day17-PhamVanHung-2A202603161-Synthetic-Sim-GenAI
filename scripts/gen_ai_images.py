"""Tạo lại ảnh AI từ report/ai_images_provenance.csv (cột service = pollinations.ai).

Mỗi dòng: file, prompt, negative, seed. Ảnh được yêu cầu 960x576 rồi cắt 36 px đáy (dải chứa logo
Pollinations của gói miễn phí) để còn 960x540.

    python scripts/gen_ai_images.py --out out/regen          # tạo lại tất cả
    python scripts/gen_ai_images.py --out out/regen g2_01    # chỉ một ảnh

Lưu ý: gói miễn phí giới hạn khoảng 1 ảnh / 45 giây; model phía dịch vụ có thể được cập nhật nên ảnh tạo lại
có thể không giống từng pixel.
"""
import argparse
import csv
import io
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
W, H, EXTRA = 960, 540, 36


def fetch(prompt, negative, seed):
    query = urllib.parse.urlencode({"width": W, "height": H + EXTRA, "seed": seed, "model": "flux",
                                    "nologo": "true", "negative_prompt": negative})
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt) + "?" + query
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "day17-lab"}), timeout=240) as r:
        return Image.open(io.BytesIO(r.read())).convert("RGB")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=ROOT / "out" / "regen")
    parser.add_argument("names", nargs="*", help="tên ảnh không đuôi, vd g2_01")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with (ROOT / "report" / "ai_images_provenance.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for row in rows:
        name = row["file"].removesuffix(".png")
        if args.names and name not in args.names:
            continue
        for attempt in range(10):
            try:
                image = fetch(row["prompt"], row["negative"], int(row["seed"]))
                break
            except Exception as error:  # noqa: BLE001
                print(f"{name}: lỗi lần {attempt + 1}: {error}")
                time.sleep(50)
        else:
            continue
        if image.size != (W, H + EXTRA):
            image = image.resize((W, H + EXTRA))
        image.crop((0, 0, W, H)).save(args.out / row["file"])
        print(f"{name}: ok")
        time.sleep(50)


if __name__ == "__main__":
    main()
