#!/usr/bin/env python3
"""
Men's Channel — ComfyUI Image Watcher
Copies finished images from ComfyUI output → mens-channel/04-comfy-images/
Run from Terminal: python3 ~/mens-channel/watch-images.py
"""

import time, os, shutil, glob

COMFY_OUTPUT_DIR = os.path.expanduser("~/Documents/ComfyUI/output")
MENS_CHANNEL_DIR = os.path.expanduser("~/mens-channel/04-comfy-images")

PREFIXES = [
    "bg_dark_gold_",
    "bg_dark_navy_",
    "bg_warm_amber_",
    "bg_dark_stone_",
    "bg_deep_burgundy_",
    "char_provider_",
    "char_thinker_",
    "char_first_gen_",
    "char_brotherhood_",
    "char_chanakya_",
    "char_son_parent_",
    "reel_cover_burden_",
    "reel_cover_chanakya_",
]

os.makedirs(MENS_CHANNEL_DIR, exist_ok=True)

print("👁  Watching for men's channel images...")
print(f"   Source : {COMFY_OUTPUT_DIR}")
print(f"   Dest   : {MENS_CHANNEL_DIR}")
print(f"   Tracking {len(PREFIXES)} image prefixes\n")

seen = set(os.path.basename(f) for f in glob.glob(os.path.join(MENS_CHANNEL_DIR, "*.png")))
total = 0

while True:
    for f in sorted(glob.glob(os.path.join(COMFY_OUTPUT_DIR, "*.png"))):
        fname = os.path.basename(f)
        if fname not in seen and any(fname.startswith(p) for p in PREFIXES):
            dest = os.path.join(MENS_CHANNEL_DIR, fname)
            shutil.copy2(f, dest)
            total += 1
            print(f"  ✅ [{total}/13] {fname}")
            seen.add(fname)
            if total == 13:
                print("\n🎉 All 13 images copied to mens-channel/04-comfy-images/")
                print("   Open Finder → mens-channel → 04-comfy-images to review!")
    time.sleep(3)
