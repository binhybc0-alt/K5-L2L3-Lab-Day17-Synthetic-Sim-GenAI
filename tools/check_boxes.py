"""Kiem tra boxes.xml cua nhom anh AI.

Dung:
    python tools/check_boxes.py

Kiem tra:
  1. So anh trong ai_images/ khop voi <image> trong boxes.xml
  2. Chi dung 3 nhan: person, car, bus
  3. Moi box co kich thuoc >= 20x20 px
  4. Thong ke so luong box theo tung lop va theo tung nhom
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG_DIR = ROOT / "ai_images"
BOXES_XML = IMG_DIR / "boxes.xml"

ALLOWED_LABELS = {"person", "car", "bus"}
MIN_SIZE = 20
EXPECTED_TOTAL = 22


def main() -> int:
    if not BOXES_XML.exists():
        print(f"[LOI] Khong tim thay {BOXES_XML}")
        return 1

    tree = ET.parse(BOXES_XML)
    root = tree.getroot()

    # --- 1. Anh tren dia ---
    disk_images = sorted(p.name for p in IMG_DIR.glob("*.png"))
    xml_images = []
    per_image: dict[str, list[dict]] = {}
    label_counts: Counter[str] = Counter()
    small_boxes: list[str] = []
    bad_labels: set[str] = set()
    out_of_range: list[str] = []

    for img in root.findall("image"):
        name = img.get("name", "")
        xml_images.append(name)
        iw = int(img.get("width", "0"))
        ih = int(img.get("height", "0"))
        boxes = []
        for box in img.findall("box"):
            label = box.get("label", "")
            xtl = float(box.get("xtl", "0"))
            ytl = float(box.get("ytl", "0"))
            xbr = float(box.get("xbr", "0"))
            ybr = float(box.get("ybr", "0"))
            w = xbr - xtl
            h = ybr - ytl
            label_counts[label] += 1
            boxes.append({"label": label, "w": w, "h": h})
            if label not in ALLOWED_LABELS:
                bad_labels.add(label)
            if w < MIN_SIZE or h < MIN_SIZE:
                small_boxes.append(
                    f"{name}: {label} {w:.0f}x{h:.0f} "
                    f"({xtl:.0f},{ytl:.0f})-({xbr:.0f},{ybr:.0f})"
                )
            if xtl < 0 or ytl < 0 or xbr > iw or ybr > ih:
                out_of_range.append(
                    f"{name}: {label} {xtl:.0f},{ytl:.0f}-{xbr:.0f},{ybr:.0f} "
                    f"vuot khung {iw}x{ih}"
                )
        per_image[name] = boxes

    errors: list[str] = []
    warnings: list[str] = []

    # Anh thieu trong XML / thua tren dia
    missing = sorted(set(disk_images) - set(xml_images))
    extra = sorted(set(xml_images) - set(disk_images))
    for m in missing:
        errors.append(f"Anh co tren dia nhung khong co trong boxes.xml: {m}")
    for e in extra:
        errors.append(f"boxes.xml co anh khong ton tai tren dia: {e}")

    dup = [k for k, v in Counter(xml_images).items() if v > 1]
    for d in dup:
        errors.append(f"Anh biet lap trong boxes.xml: {d}")

    # Tong so anh
    if len(disk_images) != EXPECTED_TOTAL:
        warnings.append(
            f"Tong so anh tren dia la {len(disk_images)} (ky vong {EXPECTED_TOTAL})"
        )
    if len(xml_images) != EXPECTED_TOTAL:
        warnings.append(
            f"Tong so <image> trong boxes.xml la {len(xml_images)} (ky vong {EXPECTED_TOTAL})"
        )

    # Nhan
    if bad_labels:
        errors.append(f"Nhan ngoai 3 lop cho phep: {sorted(bad_labels)}")

    # Box nho
    for s in small_boxes:
        errors.append(f"Box nho hon {MIN_SIZE}x{MIN_SIZE} px -> {s}")

    # Box vuot khung
    for s in out_of_range:
        warnings.append(f"Box vuot khung -> {s}")

    # --- Bao cao ---
    print("=" * 68)
    print("KIEM TRA ai_images/boxes.xml")
    print("=" * 68)
    print(f"Anh tren dia      : {len(disk_images)}")
    print(f"<image> trong XML : {len(xml_images)}")
    print(f"Tong so box       : {sum(label_counts.values())}")
    print()
    print("Thong ke box theo lop:")
    for label in ["person", "car", "bus"]:
        print(f"  {label:<8} {label_counts.get(label, 0):>4}")
    extra_labels = {k: v for k, v in label_counts.items() if k not in ALLOWED_LABELS}
    for label, count in sorted(extra_labels.items()):
        print(f"  {label:<8} {count:>4}   <-- nhan khong hop le")
    print()

    print("Thong ke theo nhom:")
    groups: dict[str, Counter] = defaultdict(Counter)
    for name, boxes in per_image.items():
        group = name.split("_")[0]
        groups[group][f"{len(boxes)} box"] += 1
        for b in boxes:
            groups[group][b["label"]] += 1
    for group in sorted(groups):
        g = groups[group]
        n_img = sum(v for k, v in g.items() if k.endswith(" box"))
        detail = ", ".join(f"{l}={g[l]}" for l in ["person", "car", "bus"] if g[l])
        print(f"  {group}: {n_img} anh, {detail}")
    print()

    # Anh khong co box
    empty = [name for name, boxes in per_image.items() if not boxes]
    if empty:
        warnings.append(f"Anh khong co box nao: {empty}")

    if warnings:
        print("CANH BAO:")
        for w in warnings:
            print(f"  [warn] {w}")
        print()

    if errors:
        print("LOI:")
        for e in errors:
            print(f"  [error] {e}")
        print()
        print(f"=> KHONG DAT: {len(errors)} loi, {len(warnings)} canh bao")
        return 1

    print("=> DAT: khong co loi nao.")
    if warnings:
        print(f"   ({len(warnings)} canh bao nen luu y)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
