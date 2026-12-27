#!/usr/bin/env python3
"""
Programmatic Blue Ridge Original Image Sync & Build Pipeline.
Downloads official PSCL Blue Ridge, The Altius, and The Promenade assets,
optimizes them to WebP under images/, rebuilds Blue Ridge pages and blogs,
and runs security & compliance audits.
"""

import argparse
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "images"
TMP_DIR = pathlib.Path("/tmp/pscl_br_sync")

PSCL_ASSETS = [
    ("blue-ridge-township-hero", "https://www.pscl.in/wp-content/uploads/2025/10/ANK440_7834a_LR.webp"),
    ("blue-ridge-the-altius", "https://www.pscl.in/wp-content/uploads/2025/10/Altius-scaled.webp"),
    ("blue-ridge-the-promenade", "https://www.pscl.in/wp-content/uploads/2026/07/The-Promenade-new.jpeg"),
    ("blue-ridge-promenade-3bhk-plan", "https://www.pscl.in/wp-content/uploads/2026/07/3bhk-1.png"),
    ("blue-ridge-promenade-4bhk-plan", "https://www.pscl.in/wp-content/uploads/2026/07/4bhk-1.png"),
    ("blue-ridge-golf-pathway", "https://www.pscl.in/wp-content/uploads/2025/10/Golf-Pathway.webp"),
    ("blue-ridge-life-1", "https://www.pscl.in/wp-content/uploads/2025/10/PS_DSC_0008-1_2.webp"),
    ("blue-ridge-life-2", "https://www.pscl.in/wp-content/uploads/2025/10/PS_DSC_00134-1.webp"),
    ("blue-ridge-life-3", "https://www.pscl.in/wp-content/uploads/2025/10/PS_DSC_00133-1.webp"),
    ("blue-ridge-view", "https://www.pscl.in/the-promenade-hinjawadi/images/gallery/blue-ridge-view.png"),
    ("blue-ridge-altius-gallery-1", "https://www.pscl.in/wp-content/uploads/2025/09/1_1_11zon-1-scaled.jpg"),
    ("blue-ridge-altius-gallery-2", "https://www.pscl.in/wp-content/uploads/2025/09/2_2_11zon-1-scaled.jpg"),
    ("blue-ridge-promenade-amenities", "https://www.pscl.in/wp-content/uploads/2026/07/amenities-pro-1.png"),
    ("blue-ridge-promenade-map", "https://www.pscl.in/wp-content/uploads/2026/07/map-dark-theme.png"),
]


def sync_images():
    from PIL import Image

    TMP_DIR.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    for name, url in PSCL_ASSETS:
        ext = url.rsplit(".", 1)[-1].lower()
        raw = TMP_DIR / f"{name}.{ext}"
        subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", "-o", str(raw), url], check=True)
        size = raw.stat().st_size
        ftype = subprocess.check_output(["file", "-b", str(raw)], text=True).strip()
        if size < 5000 or "HTML" in ftype:
            raise RuntimeError(f"Failed downloading {url}: size={size}, type={ftype}")

        dest = IMAGES_DIR / f"{name}.webp"
        with Image.open(raw) as im:
            if im.mode in ("P", "RGBA", "LA") and ext != "png":
                im = im.convert("RGB")
            w, h = im.size
            if w > 1600:
                nh = int(h * 1600 / w)
                im = im.resize((1600, nh), Image.LANCZOS)
            im.save(dest, "WEBP", quality=82, method=6)
        print(f"Synced {dest.name} ({dest.stat().st_size} bytes)")


def verify_local_assets():
    missing = [name for name, _ in PSCL_ASSETS if not (IMAGES_DIR / f"{name}.webp").exists()]
    if missing:
        raise RuntimeError(f"Missing Blue Ridge WebP assets: {missing}")
    print(f"Verified all {len(PSCL_ASSETS)} Blue Ridge WebP assets in images/.")


def run_pipeline(skip_download: bool):
    if not skip_download:
        sync_images()
    verify_local_assets()

    for script in [
        "scripts/build_blue_ridge_ecosystem.py",
        "scripts/generate_project_deep_blogs.py",
        "scripts/audit_security.py",
        "scripts/comprehensive_gap_analysis.py",
        "scripts/audit_google_policies_compliance.py",
    ]:
        subprocess.run([sys.executable, str(ROOT / script)], cwd=str(ROOT), check=True)


def main():
    parser = argparse.ArgumentParser(description="Programmatic Blue Ridge image sync & rebuild pipeline")
    parser.add_argument("--skip-download", action="store_true", help="Verify existing WebP assets and rebuild/audit")
    args = parser.parse_args()
    run_pipeline(args.skip_download)


if __name__ == "__main__":
    main()
