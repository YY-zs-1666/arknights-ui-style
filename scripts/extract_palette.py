#!/usr/bin/env python3
"""Extract dominant + accent colors from game screenshots.

Usage:
    python extract_palette.py <image-or-folder> [--k 8] [--accent] [--json]

Requires Pillow and NumPy. Deterministic k-means (seeded) so repeated runs
on the same screenshot produce the same hex values.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def to_hex(rgb) -> str:
    return "#%02X%02X%02X" % tuple(int(round(float(c))) for c in rgb)


def kmeans(px: np.ndarray, k: int, iters: int = 12, seed: int = 0):
    rng = np.random.default_rng(seed)
    k = min(k, len(px))
    centers = px[rng.choice(len(px), k, replace=False)].astype(np.float32)
    labels = np.zeros(len(px), dtype=np.int32)
    for _ in range(iters):
        d = ((px[:, None, :].astype(np.float32) - centers[None, :, :]) ** 2).sum(-1)
        labels = d.argmin(1)
        for i in range(k):
            m = px[labels == i]
            if len(m):
                centers[i] = m.mean(0)
    return centers, np.bincount(labels, minlength=k)


def analyze(path: Path, k: int, accent: bool) -> dict:
    im = Image.open(path).convert("RGB")
    im.thumbnail((420, 420))
    px = np.asarray(im).reshape(-1, 3)
    centers, counts = kmeans(px, k)
    order = np.argsort(-counts)
    total = len(px)
    result = {
        "file": str(path),
        "dominant": [
            {"hex": to_hex(centers[i]), "pct": round(float(counts[i]) / total * 100, 1)}
            for i in order
        ],
    }
    if accent:
        hsv = np.asarray(Image.fromarray(px.reshape(1, -1, 3)).convert("HSV")).reshape(-1, 3)
        mask = (hsv[:, 1] > 110) & (hsv[:, 2] > 110)
        acc = px[mask]
        result["accent_pct"] = round(len(acc) / total * 100, 2)
        if len(acc) >= 200:
            step = max(1, len(acc) // 12000)
            centers2, counts2 = kmeans(acc[::step], min(5, len(acc[::step])))
            order2 = np.argsort(-counts2)
            result["accent"] = [
                {"hex": to_hex(centers2[i]), "pct": round(float(counts2[i]) / counts2.sum() * 100, 1)}
                for i in order2
            ]
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract palette from screenshots")
    ap.add_argument("path", help="image file or folder")
    ap.add_argument("--k", type=int, default=8, help="dominant color clusters (default 8)")
    ap.add_argument("--accent", action="store_true", help="also cluster saturated accent pixels")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    args = ap.parse_args()

    p = Path(args.path).expanduser()
    files = sorted(x for x in p.rglob("*") if x.suffix.lower() in IMG_EXT) if p.is_dir() else [p]
    if not files:
        print(f"no images found at {p}", file=sys.stderr)
        return 1

    results = [analyze(f, args.k, args.accent) for f in files]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    for r in results:
        print(f"## {Path(r['file']).name}")
        print("  dominant:", ", ".join(f"{c['hex']} {c['pct']}%" for c in r["dominant"]))
        if "accent" in r:
            print(f"  accent ({r['accent_pct']}% of pixels):",
                  ", ".join(f"{c['hex']} {c['pct']}%" for c in r["accent"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
