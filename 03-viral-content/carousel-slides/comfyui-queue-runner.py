#!/usr/bin/env python3
"""
ComfyUI Parallel Queue Runner — Men's Channel
==========================================
Polls ComfyUI until the current job finishes, then queues
all our image generation jobs without touching the active workflow.

Run this from Terminal:
  python3 comfyui-queue-runner.py

It will wait patiently until ComfyUI is free, then fire all jobs.
You can leave it running in the background — it won't conflict.
"""

import json
import time
import uuid
import urllib.request
import urllib.error
import os

COMFY_URL = "http://127.0.0.1:8000"
CLIENT_ID = str(uuid.uuid4())  # unique ID so we don't clash with other clients
POLL_INTERVAL = 5  # seconds between checks
CHECKPOINT = "sd_xl_base_1.0.safetensors"  # confirmed model on this machine
COMFY_OUTPUT_DIR = os.path.expanduser("~/Documents/ComfyUI/output")
MENS_CHANNEL_DIR = os.path.expanduser("~/mens-channel/04-comfy-images")
os.makedirs(MENS_CHANNEL_DIR, exist_ok=True)

LOG_DIR = os.path.dirname(os.path.abspath(__file__)) + "/comfy-outputs"
os.makedirs(LOG_DIR, exist_ok=True)

# ─────────────────────────────────────────────────────────────
# WORKFLOW BUILDER
# ─────────────────────────────────────────────────────────────

def build_text_to_image_workflow(positive_prompt, negative_prompt, filename_prefix, width=1080, height=1080, steps=30, cfg=7.5, seed=None):
    """
    Builds a standard SDXL/SD1.5 ComfyUI workflow JSON.
    Uses whatever checkpoint is already loaded in ComfyUI.
    """
    if seed is None:
        import random
        seed = random.randint(0, 2**32 - 1)

    return {
        "3": {
            "inputs": {
                "seed": seed,
                "steps": steps,
                "cfg": cfg,
                "sampler_name": "dpmpp_2m",
                "scheduler": "karras",
                "denoise": 1.0,
                "model": ["4", 0],
                "positive": ["6", 0],
                "negative": ["7", 0],
                "latent_image": ["5", 0]
            },
            "class_type": "KSampler"
        },
        "4": {
            "inputs": {"ckpt_name": CHECKPOINT},
            "class_type": "CheckpointLoaderSimple"
        },
        "5": {
            "inputs": {
                "width": width,
                "height": height,
                "batch_size": 1
            },
            "class_type": "EmptyLatentImage"
        },
        "6": {
            "inputs": {
                "text": positive_prompt,
                "clip": ["4", 1]
            },
            "class_type": "CLIPTextEncode"
        },
        "7": {
            "inputs": {
                "text": negative_prompt,
                "clip": ["4", 1]
            },
            "class_type": "CLIPTextEncode"
        },
        "8": {
            "inputs": {"samples": ["3", 0], "vae": ["4", 2]},
            "class_type": "VAEDecode"
        },
        "9": {
            "inputs": {
                "filename_prefix": filename_prefix,
                "images": ["8", 0]
            },
            "class_type": "SaveImage"
        }
    }


# ─────────────────────────────────────────────────────────────
# IMAGE JOBS — All backgrounds & characters for the channel
# ─────────────────────────────────────────────────────────────

NEG = "cartoonish, anime, bright colors, stock photo, western features, blond hair, blue eyes, flat lighting, overexposed, grainy, low quality, ugly, deformed, text, watermark"

JOBS = [
    # ── BACKGROUND TEXTURES ──────────────────────────────────────
    {
        "prefix": "bg_dark_gold_01",
        "positive": "dark abstract background, deep charcoal black, subtle gold geometric patterns, faint ancient Indian mandala motifs, very dark minimalist, 1080x1080, no people, no faces, sophisticated luxury dark aesthetic, subtle grain, print quality, 8k",
        "negative": NEG + ", people, faces, white background, pastel, busy",
        "width": 1080, "height": 1080
    },
    {
        "prefix": "bg_dark_navy_smoke_01",
        "positive": "dark abstract background, deep navy blue to black gradient, subtle smoke fog texture, minimalist, sophisticated, no people, no text, cinematic dark atmosphere, high quality, subtle light rays from one corner, 8k",
        "negative": NEG + ", people, faces, white background, colorful",
        "width": 1080, "height": 1080
    },
    {
        "prefix": "bg_warm_amber_01",
        "positive": "dark abstract background, very dark warm tones, subtle amber gold bokeh out of focus, minimalist, text-ready background, no people, cinematic dark aesthetic, warm shadow tones, print quality, 8k",
        "negative": NEG + ", people, faces, white background",
        "width": 1080, "height": 1080
    },
    {
        "prefix": "bg_dark_stone_01",
        "positive": "dark textured background, ancient stone wall texture, very dark, subtle cracks and grain, minimalist, sophisticated, no people, texture for text overlay, dark charcoal tones, cinematic quality, 8k",
        "negative": NEG + ", people, faces, bright, colorful",
        "width": 1080, "height": 1080
    },
    {
        "prefix": "bg_deep_burgundy_01",
        "positive": "dark abstract background, deep dark burgundy red, subtle texture, very dark minimalist, no people, cinematic quality, premium feel, subtle vignette, print quality, 8k",
        "negative": NEG + ", people, faces, white background, bright red",
        "width": 1080, "height": 1080
    },

    # ── CHARACTER ART ─────────────────────────────────────────────
    {
        "prefix": "char_provider_01",
        "positive": "cinematic portrait of a young Indian man late 20s, strong jaw, slight exhaustion in eyes but dignified, dark formal shirt, dramatic rim lighting from behind, dark background with warm amber glow, photorealistic oil painting style, 8k, chiaroscuro lighting, emotional depth, south asian features, dark hair, quiet strength",
        "negative": NEG,
        "width": 1080, "height": 1080
    },
    {
        "prefix": "char_thinker_2am_01",
        "positive": "cinematic portrait of Indian man mid-30s sitting alone at night, blue light on face, dark room, one hand on forehead, pensive introspective expression, deep in thought, subtle worry lines, dark background, rim lighting, photorealistic illustration style, high contrast, emotional depth, south asian features",
        "negative": NEG,
        "width": 1080, "height": 1080
    },
    {
        "prefix": "char_first_gen_01",
        "positive": "cinematic portrait of Indian young man early 20s, confident but slightly uncertain expression, plain dark background, simple white shirt, look of someone building from nothing, dramatic side lighting, rim light, photorealistic oil painting style, moody atmosphere, brown skin, dark hair, soulful eyes, quiet determination",
        "negative": NEG,
        "width": 1080, "height": 1080
    },
    {
        "prefix": "char_brotherhood_01",
        "positive": "cinematic image of two young Indian men sitting together, one hand on other's shoulder, late night city lights bokeh background, strong fraternal bond, dark moody tone, warm rim lighting, photorealistic illustration, high contrast, emotional depth, south asian features, candid feel",
        "negative": NEG + ", posed stock photo",
        "width": 1080, "height": 1080
    },
    {
        "prefix": "char_chanakya_01",
        "positive": "cinematic illustration of ancient Indian male figure, statesman philosopher, strong dignified posture, dark robes, dramatic torchlight, ancient stone architecture background, Chanakya inspired, sharp intelligent eyes, commanding presence, chiaroscuro lighting, oil painting style, dark gold tones, hyperdetailed, 8k, historical realism, south asian features",
        "negative": NEG + ", modern clothing, western features, fantasy elements",
        "width": 1080, "height": 1080
    },
    {
        "prefix": "char_son_parent_01",
        "positive": "cinematic image two Indian men, one older 50s tired dignified, one younger late 20s, younger man's hand on older man's shoulder quiet support, dark background, warm amber rim lighting, emotional quiet moment, photorealistic illustration, moody dark aesthetic, high contrast, hyperdetailed, oil painting texture",
        "negative": NEG + ", bright, happy vacation photo",
        "width": 1080, "height": 1080
    },

    # ── REEL COVER VERTICALS ──────────────────────────────────────
    {
        "prefix": "reel_cover_burden_01",
        "positive": "cinematic dark vertical poster, Indian man silhouette from behind, standing alone, city lights below, dark moody atmosphere, dramatic rim lighting, weight of the world feeling, photorealistic illustration style, 1080x1920, no text, deep dark tones",
        "negative": NEG,
        "width": 1080, "height": 1920
    },
    {
        "prefix": "reel_cover_chanakya_01",
        "positive": "cinematic dark vertical poster, ancient India aesthetic, candle light, stone temple architecture, dramatic shadows, gold accents, moody atmosphere, vertical 1080x1920, no text, historical Indian art style, sophisticated",
        "negative": NEG,
        "width": 1080, "height": 1920
    },
]


# ─────────────────────────────────────────────────────────────
# QUEUE LOGIC
# ─────────────────────────────────────────────────────────────

def get_queue_status():
    try:
        with urllib.request.urlopen(f"{COMFY_URL}/queue", timeout=5) as r:
            return json.loads(r.read())
    except Exception:
        return None

def is_busy():
    status = get_queue_status()
    if status is None:
        return True  # assume busy if can't connect
    running = len(status.get("queue_running", []))
    pending = len(status.get("queue_pending", []))
    return (running + pending) > 0

def queue_prompt(workflow):
    payload = json.dumps({
        "prompt": workflow,
        "client_id": CLIENT_ID
    }).encode("utf-8")
    req = urllib.request.Request(
        f"{COMFY_URL}/prompt",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read())
    except Exception as e:
        return {"error": str(e)}


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print("ComfyUI Parallel Queue Runner — Men's Channel")
    print("=" * 60)
    print(f"Target: {COMFY_URL}")
    print(f"Jobs queued: {len(JOBS)}")
    print(f"Client ID: {CLIENT_ID[:8]}...")
    print()

    # Wait for ComfyUI to become free
    print("Waiting for ComfyUI to finish current job...")
    wait_count = 0
    while is_busy():
        wait_count += 1
        status = get_queue_status()
        if status:
            running = len(status.get("queue_running", []))
            pending = len(status.get("queue_pending", []))
            print(f"  [{wait_count * POLL_INTERVAL}s] Running: {running}, Pending: {pending} — waiting...")
        else:
            print(f"  [{wait_count * POLL_INTERVAL}s] ComfyUI busy or not responding — retrying...")
        time.sleep(POLL_INTERVAL)

    print()
    print("✓ ComfyUI is free! Queueing our jobs now...")
    print()

    results = []
    for i, job in enumerate(JOBS, 1):
        workflow = build_text_to_image_workflow(
            positive_prompt=job["positive"],
            negative_prompt=job["negative"],
            filename_prefix=job["prefix"],
            width=job.get("width", 1080),
            height=job.get("height", 1080),
        )
        result = queue_prompt(workflow)
        if "error" in result:
            print(f"  ✗ [{i}/{len(JOBS)}] {job['prefix']} — ERROR: {result['error']}")
        else:
            prompt_id = result.get("prompt_id", "?")
            print(f"  ✓ [{i}/{len(JOBS)}] {job['prefix']} — queued (id: {prompt_id[:8]}...)")
        results.append({"job": job["prefix"], "result": result})
        time.sleep(0.3)  # small delay between queues to be gentle

    print()
    print("=" * 60)
    print(f"Done! {len(JOBS)} jobs queued in ComfyUI.")
    print(f"Images will save to your ComfyUI output folder.")
    print(f"Output naming prefix is set for each job above.")
    print("=" * 60)

    # Save run log
    log_path = os.path.join(LOG_DIR, "queue-run-log.json")
    with open(log_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nLog saved: {log_path}")

    # ── AUTO-WATCHER: move our images to mens-channel as they arrive ──
    our_prefixes = [job["prefix"] for job in JOBS]
    print()
    print("=" * 60)
    print("Watching for completed images...")
    print(f"Will move to: {MENS_CHANNEL_DIR}")
    print("(Ctrl+C to stop watching)")
    print("=" * 60)

    moved_total = 0
    try:
        while True:
            for prefix in our_prefixes:
                pattern_matches = [
                    f for f in os.listdir(COMFY_OUTPUT_DIR)
                    if f.startswith(prefix) and f.endswith(".png")
                ] if os.path.exists(COMFY_OUTPUT_DIR) else []
                for fname in pattern_matches:
                    src = os.path.join(COMFY_OUTPUT_DIR, fname)
                    dst = os.path.join(MENS_CHANNEL_DIR, fname)
                    if not os.path.exists(dst):
                        import shutil
                        shutil.copy2(src, dst)
                        moved_total += 1
                        print(f"  → Moved: {fname}")
            time.sleep(3)
    except KeyboardInterrupt:
        print(f"\nWatcher stopped. Total images moved: {moved_total}")
