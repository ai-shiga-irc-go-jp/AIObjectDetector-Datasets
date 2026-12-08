#!/usr/bin/env python3
"""
Convert a YOLO-format object detection dataset (images/ + labels/ + dataset.yaml)
into Apple Create ML Object Detection format (annotations.json).

Copyright (c) 2026 Southern Industrial Research Center of Shiga Prefecture
Licensed under CC BY 4.0 / MIT.
"""

import argparse
import json
import os
from pathlib import Path
from PIL import Image


def load_classes(yaml_path: Path) -> dict[int, str]:
    classes: dict[int, str] = {}
    in_names = False
    for raw in yaml_path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line.strip() == "names:":
            in_names = True
            continue
        if in_names:
            if not raw.startswith((" ", "\t")):
                break
            key, val = line.strip().split(":", 1)
            classes[int(key.strip())] = val.strip().strip('"').strip("'")
    return classes


def convert(dataset_dir: Path, output_json: Path) -> None:
    img_dir = dataset_dir / "images"
    lbl_dir = dataset_dir / "labels"
    yaml_path = dataset_dir / "dataset.yaml"

    classes = load_classes(yaml_path)
    annotations = []

    image_exts = {".jpg", ".jpeg", ".png"}
    for img_path in sorted(img_dir.iterdir()):
        if img_path.suffix.lower() not in image_exts:
            continue
        with Image.open(img_path) as img:
            img_w, img_h = img.size

        lbl_path = lbl_dir / f"{img_path.stem}.txt"
        entry = {"image": img_path.name, "annotations": []}

        if lbl_path.exists():
            for line in lbl_path.read_text(encoding="utf-8").splitlines():
                parts = line.strip().split()
                if len(parts) < 5:
                    continue
                cls_id = int(parts[0])
                cx_norm, cy_norm, w_norm, h_norm = map(float, parts[1:5])
                entry["annotations"].append({
                    "label": classes.get(cls_id, str(cls_id)),
                    "coordinates": {
                        "x": int(cx_norm * img_w),
                        "y": int(cy_norm * img_h),
                        "width": int(w_norm * img_w),
                        "height": int(h_norm * img_h),
                    },
                })
        annotations.append(entry)

    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(json.dumps(annotations, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Converted {len(annotations)} images -> {output_json}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert YOLO dataset to Apple Create ML annotations.json")
    parser.add_argument("dataset_dir", type=Path, help="Dataset root containing images/, labels/, dataset.yaml")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Output JSON path (default: <dataset_dir>/images/annotations.json)")
    args = parser.parse_args()
    out = args.output or (args.dataset_dir / "images" / "annotations.json")
    convert(args.dataset_dir, out)


if __name__ == "__main__":
    main()
