#!/usr/bin/env python3
"""
Short Drama Media Generation Script (MiniMax adapter)
Part of the generate-media skill.
Phase 1: Generate character/scene/prop reference images (MiniMax Image API)
Phase 2: Generate storyboard images with character references (MiniMax Image API)
Phase 3: Generate videos (MiniMax Hailuo 02 Video API)
"""
import os
import re
import json
import time
import sys
import base64
from pathlib import Path

import requests
from PIL import Image

# ========== Configuration ==========
PROJECT_DIR = Path(__file__).parent
EPISODES_DIR = PROJECT_DIR / "episodes"
CHARACTERS_DIR = PROJECT_DIR / "characters"
SCENES_DIR = PROJECT_DIR / "scenes"
PROPS_DIR = PROJECT_DIR / "props"


def load_api_config():
    """Load MiniMax API parameters from config file and environment variables."""
    api_key = None
    api_host = "https://api.minimax.chat"
    image_model = "image-01"
    video_model = "hailuo-02"

    config_path = Path("../../.config/api_keys.json")
    if config_path.exists():
        with open(config_path) as f:
            config = json.load(f)
        api_key = config.get("minimax_api_key")
        api_host = config.get("minimax_api_host", api_host)
        image_model = config.get("minimax_image_model", image_model)
        video_model = config.get("minimax_video_model", video_model)

    # Environment variables take priority
    api_key = os.environ.get("MINIMAX_API_KEY", api_key)
    api_host = os.environ.get("MINIMAX_API_HOST", api_host)
    image_model = os.environ.get("MINIMAX_IMAGE_MODEL", image_model)
    video_model = os.environ.get("MINIMAX_VIDEO_MODEL", video_model)

    if not api_key:
        raise RuntimeError("MINIMAX_API_KEY not found. Configure api_keys.json or set environment variable.")

    return api_key, api_host, image_model, video_model


api_key, api_host, image_model, video_model = load_api_config()
print(f"MiniMax API configured | Host: {api_host}")
print(f"Image model: {image_model} | Video model: {video_model}")


# ========== HTTP Utilities ==========

def minimax_headers():
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }


# ========== Image Generation (Async Task Pattern) ==========

def generate_image(prompt: str, aspect_ratio: str = "16:9", n: int = 1, timeout_minutes: int = 10) -> list:
    """Call MiniMax Image API to generate images. Returns list of image URLs."""
    submit_url = f"{api_host}/v1/image/generation"
    submit_body = {
        "model": image_model,
        "prompt": prompt,
        "n": n,
        "aspect_ratio": aspect_ratio
    }

    resp = requests.post(submit_url, headers=minimax_headers(), json=submit_body, timeout=60)
    resp.raise_for_status()
    data = resp.json()

    if data.get("code") != 0:
        raise RuntimeError(f"Image generation submission failed: {data}")

    task_id = data["task_id"]
    print(f"  Image task submitted: {task_id}")

    query_url = f"{api_host}/v1/query/image_generation"
    deadline = time.time() + timeout_minutes * 60

    while time.time() < deadline:
        time.sleep(3)
        resp = requests.get(query_url, headers=minimax_headers(), params={"task_id": task_id}, timeout=30)
        resp.raise_for_status()
        qdata = resp.json()

        status = qdata.get("status", "")
        if status == "Success":
            result = qdata.get("result", [])
            if result:
                urls = [item.get("url", "") for item in result]
                print(f"  Image generation success: {len(urls)} images")
                return urls
            else:
                print(f"  Image generation success but no results")
                return []
        elif status == "Failed":
            raise RuntimeError(f"Image generation failed: {qdata}")

        elapsed = int(time.time() - (deadline - timeout_minutes * 60))
        print(f"  Waiting... ({elapsed}s)")

    raise TimeoutError(f"Image generation timed out ({timeout_minutes}min): {task_id}")


def download_image(url: str, output_path: str) -> bool:
    """Download image to specified path."""
    try:
        resp = requests.get(url, timeout=120)
        resp.raise_for_status()
        with open(output_path, "wb") as f:
            f.write(resp.content)
        return True
    except Exception as e:
        print(f"  Image download failed: {e}")
        return False


def image_to_base64(image_path: str) -> str:
    """Convert local image to base64 Data URI."""
    with open(image_path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")

    ext = Path(image_path).suffix.lower()
    mime_map = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}
    mime = mime_map.get(ext, "image/png")

    return f"data:{mime};base64,{data}"


# ========== Phase 1: Character Reference Images ==========

def parse_character_bible(bible_path: str) -> list:
    """Parse character_bible.md, extract character names and AI drawing keywords."""
    with open(bible_path, "r", encoding="utf-8") as f:
        content = f.read()

    characters = []
    blocks = re.split(r'### 角色\d+[：:]', content)
    names_pattern = re.findall(r'### 角色\d+[：:]\s*(.+)', content)

    for i, block in enumerate(blocks[1:]):
        name = names_pattern[i].strip().split('（')[0].strip() if i < len(names_pattern) else f"Character_{i+1}"

        prompt_match = re.search(r'AI绘图关键词（英文）[：:]\s*(.+)', block)
        if prompt_match:
            ai_prompt = prompt_match.group(1).strip()
        else:
            continue

        characters.append({
            "name": name,
            "ai_prompt": ai_prompt
        })

    return characters


def generate_character_ref(char_name: str, char_prompt: str, output_dir: Path, style_suffix: str = ""):
    """Generate reference images for a single character (front full body, face close-up, side half body)."""
    views = [
        {
            "suffix": "front",
            "label": "Front full body",
            "extra": "full body front view, standing pose, white background, character reference sheet style, clean design, simple background"
        },
        {
            "suffix": "face",
            "label": "Face close-up",
            "extra": "face close-up portrait, front view, white background, detailed facial features, expressive eyes"
        },
        {
            "suffix": "side",
            "label": "Side half body",
            "extra": "upper body three quarter view, white background, character reference sheet style"
        }
    ]

    results = []
    for view in views:
        filename = f"{char_name}_{view['suffix']}.png"
        output_path = output_dir / filename

        if output_path.exists():
            print(f"  Character image exists, skipping: {filename}")
            results.append(str(output_path))
            continue

        full_prompt = f"{char_prompt}, {view['extra']}{style_suffix}"

        try:
            urls = generate_image(full_prompt, aspect_ratio="3:4", n=1)
            if urls and download_image(urls[0], str(output_path)):
                print(f"  Character {view['label']} image: {filename}")
                results.append(str(output_path))
            else:
                print(f"  Character {view['label']} image no result: {filename}")
        except Exception as e:
            print(f"  Character {view['label']} image failed: {e}")

        time.sleep(2)

    return results


def phase1_generate_characters(style_suffix: str = ""):
    """Phase 1: Generate all character reference images."""
    bible_path = CHARACTERS_DIR / "character_bible.md"
    if not bible_path.exists():
        print("character_bible.md does not exist, skipping character reference generation")
        return {}

    print("\n" + "=" * 60)
    print("Phase 1: Generate Character Reference Images (MiniMax Image API)")
    print("=" * 60)

    characters = parse_character_bible(str(bible_path))
    print(f"Found {len(characters)} characters")

    char_ref_map = {}

    for char in characters:
        print(f"\nGenerating character: {char['name']}")
        ref_images = generate_character_ref(char["name"], char["ai_prompt"], CHARACTERS_DIR, style_suffix)
        char_ref_map[char["name"]] = ref_images

    ref_index = {name: paths for name, paths in char_ref_map.items()}
    index_path = CHARACTERS_DIR / "ref_index.json"
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(ref_index, f, ensure_ascii=False, indent=2)
    print(f"\nCharacter reference index: {index_path}")

    return char_ref_map


# ========== Phase 1B: Scene 4-Grid Reference Images ==========

def phase1b_generate_scenes(style_suffix: str = ""):
    """Phase 1B: Generate scene 4-grid reference images."""
    bible_path = SCENES_DIR / "scene_bible.md"
    if not bible_path.exists():
        print("No scene_bible.md, skipping scene image generation")
        return {}

    print("\n" + "=" * 60)
    print("Phase 1B: Generate Scene 4-Grid Images (MiniMax Image API)")
    print("=" * 60)

    with open(bible_path, "r", encoding="utf-8") as f:
        content = f.read()

    scenes = {}
    scene_blocks = re.split(r'## 场景\d+[：:]', content)
    scene_names = re.findall(r'## 场景\d+[：:]\s*(.+)', content)

    for i, block in enumerate(scene_blocks[1:]):
        scene_name = scene_names[i].strip() if i < len(scene_names) else f"scene_{i+1:02d}"
        scene_id_match = re.search(r'场景ID[：:]\s*(\S+)', block)
        scene_id = scene_id_match.group(1) if scene_id_match else f"scene_{i+1:02d}"

        prompt_match = re.search(r'AI绘图关键词（英文）[：:]\s*(.+)', block)
        if not prompt_match:
            continue

        ai_prompt = prompt_match.group(1).strip()

        grid_prompt = (
            f"Four-panel reference sheet for scene design. "
            f"Top-left: front view. Top-right: left 45 view. "
            f"Bottom-left: right 45 view. Bottom-right: back view. "
            f"Each panel shows the same scene from different angles. "
            f"Scene: {ai_prompt}. "
            f"Professional environment concept art, no characters in the scene. "
            f"Clean reference lines separating the 4 panels evenly.{style_suffix}"
        )

        output_path = SCENES_DIR / f"{scene_id}_ref.png"
        if output_path.exists():
            print(f"  Existing {scene_id}_ref.png, skipping")
            scenes[scene_id] = str(output_path)
            continue

        print(f"\nScene: {scene_name} ({scene_id})")
        try:
            urls = generate_image(grid_prompt, aspect_ratio="1:1", n=1)
            if urls and download_image(urls[0], str(output_path)):
                print(f"  Scene 4-grid image: {scene_id}_ref.png")
                scenes[scene_id] = str(output_path)
            else:
                print(f"  Scene {scene_id} generation failed")
        except Exception as e:
            print(f"  Scene {scene_id} failed: {e}")

        time.sleep(2)

    index_path = SCENES_DIR / "ref_index.json"
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(scenes, f, ensure_ascii=False, indent=2)
    print(f"\nScene reference index: {index_path}")
    return scenes


# ========== Phase 1C: Prop 3-View Reference Images ==========

def phase1c_generate_props(style_suffix: str = ""):
    """Phase 1C: Generate prop 3-view reference images."""
    bible_path = PROPS_DIR / "prop_bible.md"
    if not bible_path.exists():
        print("No prop_bible.md, skipping prop image generation")
        return {}

    print("\n" + "=" * 60)
    print("Phase 1C: Generate Prop 3-View Images (MiniMax Image API)")
    print("=" * 60)

    with open(bible_path, "r", encoding="utf-8") as f:
        content = f.read()

    props = {}
    prop_blocks = re.split(r'## 道具\d+[：:]', content)
    prop_names = re.findall(r'## 道具\d+[：:]\s*(.+)', content)

    for i, block in enumerate(prop_blocks[1:]):
        prop_name = prop_names[i].strip() if i < len(prop_names) else f"prop_{i+1:02d}"
        prop_id_match = re.search(r'道具ID[：:]\s*(\S+)', block)
        prop_id = prop_id_match.group(1) if prop_id_match else f"prop_{i+1:02d}"

        prompt_match = re.search(r'AI绘图关键词（英文）[：:]\s*(.+)', block)
        if not prompt_match:
            continue

        ai_prompt = prompt_match.group(1).strip()

        grid_prompt = (
            f"Three-view reference sheet for prop design. "
            f"Left: front view. Center: side view. Right: top-down/bird's eye view. "
            f"Each panel shows the same object from different angles. "
            f"Prop: {ai_prompt}. "
            f"Isolated on clean light gray background, professional prop design reference. "
            f"Clean dividing lines separating the 3 panels horizontally.{style_suffix}"
        )

        output_path = PROPS_DIR / f"{prop_id}_ref.png"
        if output_path.exists():
            print(f"  Existing {prop_id}_ref.png, skipping")
            props[prop_id] = str(output_path)
            continue

        print(f"\nProp: {prop_name} ({prop_id})")
        try:
            urls = generate_image(grid_prompt, aspect_ratio="16:9", n=1)
            if urls and download_image(urls[0], str(output_path)):
                print(f"  Prop 3-view image: {prop_id}_ref.png")
                props[prop_id] = str(output_path)
            else:
                print(f"  Prop {prop_id} generation failed")
        except Exception as e:
            print(f"  Prop {prop_id} failed: {e}")

        time.sleep(2)

    index_path = PROPS_DIR / "ref_index.json"
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(props, f, ensure_ascii=False, indent=2)
    print(f"\nProp reference index: {index_path}")
    return props


# ========== Phase 2: Storyboard Image Generation ==========

def process_episode(ep_dir: Path, ep_num: str, style_suffix: str = ""):
    """Process a single episode: generate A/B storyboard reference images."""
    config_path = ep_dir / "storyboard_config.json"
    if not config_path.exists():
        print(f"{ep_num}: storyboard_config.json does not exist, skipping")
        return None

    with open(config_path) as f:
        config = json.load(f)

    print(f"\n{'='*50}")
    print(f"Processing {ep_num}: {config.get('episode_title', 'Unknown')}")
    print(f"{'='*50}")

    results = {"images": 0, "failed": 0}

    for part_key, part_label in [("part_a", "A"), ("part_b", "B")]:
        part = config.get(part_key)
        if not part:
            continue

        video_id = part["video_id"]
        print(f"\n--- Part {part_label} ({video_id}) ---")

        grids = part.get("storyboard_9grid", [])
        if not grids:
            continue

        all_grid_descriptions = []
        for grid in grids:
            grid_num = grid["grid_number"]
            prompt = grid.get("ai_image_prompt", "")
            if prompt:
                all_grid_descriptions.append(f"Panel {grid_num} ({grid['time_start']}s-{grid['time_end']}s): {prompt}")

        if not all_grid_descriptions:
            continue

        combined_grid_prompt = (
            f"Nine-panel storyboard grid in 3x3 layout, 16:9 aspect ratio per panel. "
            f"Each panel is a separate cinematic scene, arranged from top-left to bottom-right. "
            f"Clean thin white divider lines between panels. "
            f"Continuous story flow across panels.\n\n"
            + "\n".join(all_grid_descriptions)
            + f"\n\nProfessional storyboard art style, cinematic lighting, film quality.{style_suffix}"
        )

        img_filename = f"{video_id}_storyboard.png"
        img_path = str(ep_dir / img_filename)

        if os.path.exists(img_path):
            print(f"  Existing: {img_filename}")
            results["images"] += 1
            continue

        print(f"  Generating 9-grid storyboard image ({len(grids)} panels)...")
        try:
            urls = generate_image(combined_grid_prompt, aspect_ratio="9:16", n=1)
            if urls and download_image(urls[0], img_path):
                print(f"  Storyboard image: {img_filename}")
                results["images"] += 1
            else:
                results["failed"] += 1
        except Exception as e:
            print(f"  Storyboard image failed: {e}")
            results["failed"] += 1

        time.sleep(2)

    return results


# ========== Phase 3: Video Generation (MiniMax Hailuo 02) ==========

def generate_video_from_storyboard(
    video_id: str,
    storyboard_img_path: str,
    character_ref_paths: list,
    part_duration_seconds: int = 15,
    ep_title: str = "",
    part_atmosphere: str = "",
    synopsis: str = "",
    video_prompt: str = ""
) -> str:
    """Generate video from storyboard reference image using MiniMax Hailuo 02."""
    max_segment_duration = 10
    segment_duration = min(part_duration_seconds, max_segment_duration)

    char_ref_desc = ""
    for rp in character_ref_paths:
        char_name = Path(rp).stem.replace("_front", "").replace("_face", "").replace("_side", "")
        char_ref_desc += f" Character {char_name} should maintain consistent appearance. "

    full_video_prompt = (
        f"Generate a high quality cinematic video based on the storyboard reference image. "
        f"Duration: {segment_duration}s. 16:9 aspect ratio. "
        f"Follow the composition, framing and scene flow shown in the storyboard. "
        f"No subtitles, no text overlay, no watermarks. "
        f"Cinematic camera movement, smooth transitions. "
        f"Synchronize character lip movements with dialogue naturally. "
        f"{char_ref_desc}"
        f"Atmosphere: {part_atmosphere}. "
        f"Story: {synopsis}. "
        f"{video_prompt}"
    ).strip()

    storyboard_b64 = image_to_base64(storyboard_img_path)

    submit_url = f"{api_host}/v1/video_generation"
    submit_body = {
        "model": video_model,
        "prompt": full_video_prompt,
        "first_frame_image": storyboard_b64,
        "duration": segment_duration,
        "aspect_ratio": "16:9"
    }

    resp = requests.post(submit_url, headers=minimax_headers(), json=submit_body, timeout=60)
    resp.raise_for_status()
    data = resp.json()

    if data.get("code") != 0:
        raise RuntimeError(f"Video generation submission failed: {data}")

    task_id = data["task_id"]
    print(f"  Video task: {task_id} ({segment_duration}s)")

    query_url = f"{api_host}/v1/query/video_generation"
    deadline = time.time() + 30 * 60

    while time.time() < deadline:
        time.sleep(10)
        resp = requests.get(query_url, headers=minimax_headers(), params={"task_id": task_id}, timeout=30)
        resp.raise_for_status()
        qdata = resp.json()

        status = qdata.get("status", "")
        if status == "Success":
            download_url = qdata.get("file", {}).get("download_url", "")
            if download_url:
                video_filename = f"{video_id}.mp4"
                video_path = str(Path(storyboard_img_path).parent / video_filename)
                if download_image(download_url, video_path):
                    print(f"  Video: {video_filename}")
                    return video_path
                else:
                    raise RuntimeError("Video download failed")
            else:
                raise RuntimeError("Video download URL is empty")
        elif status == "Failed":
            raise RuntimeError(f"Video generation failed: {qdata.get('message', qdata)}")

        elapsed = int(time.time() - (deadline - 30 * 60))
        print(f"  Video generating... ({elapsed}s)")

    raise TimeoutError(f"Video generation timed out (30min): {task_id}")


def phase3_generate_videos(char_ref_map: dict, start_ep: int = 1, end_ep: int = 25):
    """Phase 3: Generate videos episode by episode."""
    print("\n" + "=" * 60)
    print("Phase 3: Generate Videos (MiniMax Hailuo 02)")
    print("=" * 60)

    video_results = []

    for ep in range(start_ep, end_ep + 1):
        ep_num = f"EP{ep:02d}"
        ep_dir = EPISODES_DIR / ep_num
        if not ep_dir.exists():
            continue

        config_path = ep_dir / "storyboard_config.json"
        if not config_path.exists():
            continue

        with open(config_path) as f:
            config = json.load(f)

        for part_key in ["part_a", "part_b"]:
            part = config.get(part_key)
            if not part:
                continue

            video_id = part["video_id"]
            storyboard_img = str(ep_dir / f"{video_id}_storyboard.png")

            if not os.path.exists(storyboard_img):
                print(f"  Storyboard image does not exist, skipping video: {video_id}")
                continue

            video_output = str(ep_dir / f"{video_id}.mp4")
            if os.path.exists(video_output):
                print(f"  Video exists: {video_id}.mp4")
                video_results.append({"video_id": video_id, "path": video_output, "status": "exists"})
                continue

            char_refs = []
            grid_characters = []
            for grid in part.get("storyboard_9grid", []):
                for char in grid.get("characters", []):
                    name = char.get("name", "")
                    if name and name not in grid_characters:
                        grid_characters.append(name)

            for name in grid_characters:
                if name in char_ref_map:
                    char_refs.extend([p for p in char_ref_map[name] if p.endswith("_front.png") or p.endswith("_face.png")])

            print(f"\nVideo: {video_id} ({part.get('duration_seconds', 15)}s)")
            try:
                video_path = generate_video_from_storyboard(
                    video_id=video_id,
                    storyboard_img_path=storyboard_img,
                    character_ref_paths=char_refs,
                    part_duration_seconds=part.get("duration_seconds", 15),
                    ep_title=config.get("episode_title", ""),
                    part_atmosphere=part.get("atmosphere", {}).get("overall_mood", ""),
                    synopsis=config.get("synopsis", ""),
                    video_prompt=part.get("video_prompt", "")
                )
                video_results.append({"video_id": video_id, "path": video_path, "status": "generated"})
            except Exception as e:
                print(f"  Video failed: {e}")
                video_results.append({"video_id": video_id, "path": None, "status": "failed", "error": str(e)})

            time.sleep(5)

    return video_results


# ========== Media Index ==========

def generate_media_index(start_ep, end_ep):
    """Generate media file index."""
    index = {
        "characters": [],
        "scenes": [],
        "props": [],
        "episodes": []
    }

    if CHARACTERS_DIR.exists():
        for f in sorted(CHARACTERS_DIR.iterdir()):
            if f.suffix == ".png":
                index["characters"].append({
                    "filename": f.name,
                    "size_bytes": f.stat().st_size
                })

    if SCENES_DIR.exists():
        for f in sorted(SCENES_DIR.iterdir()):
            if f.suffix == ".png":
                index["scenes"].append({
                    "filename": f.name,
                    "size_bytes": f.stat().st_size
                })

    if PROPS_DIR.exists():
        for f in sorted(PROPS_DIR.iterdir()):
            if f.suffix == ".png":
                index["props"].append({
                    "filename": f.name,
                    "size_bytes": f.stat().st_size
                })

    for ep in range(start_ep, end_ep + 1):
        ep_num = f"EP{ep:02d}"
        ep_dir = EPISODES_DIR / ep_num
        if not ep_dir.exists():
            continue

        ep_entry = {"episode": ep_num, "files": []}
        for f in sorted(ep_dir.iterdir()):
            if f.suffix in (".png", ".mp4"):
                ep_entry["files"].append({
                    "filename": f.name,
                    "type": "video" if f.suffix == ".mp4" else "image",
                    "size_bytes": f.stat().st_size
                })
        index["episodes"].append(ep_entry)

    index_path = PROJECT_DIR / "media_index.json"
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    print(f"\nMedia index: {index_path}")


# ========== Main ==========

def main():
    start_ep = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    end_ep = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    skip_chars = "--skip-chars" in sys.argv
    skip_video = "--skip-video" in sys.argv
    images_only = "--images-only" in sys.argv

    print(f"Short Drama Media Generation (MiniMax)")
    print(f"Project: {PROJECT_DIR}")
    print(f"Range: EP{start_ep:02d} - EP{end_ep:02d}")

    style_suffix = ""
    metadata_path = PROJECT_DIR / "metadata.json"
    if metadata_path.exists():
        with open(metadata_path) as f:
            meta = json.load(f)
        vs = meta.get("visual_style", {})
        style_suffix = ", " + vs.get("prompt_suffix", "") if vs.get("prompt_suffix") else ""

    if style_suffix:
        print(f"Visual style suffix loaded")

    # Phase 1: Character reference images
    if skip_chars:
        print("\nSkipping character reference generation (using existing)")
        ref_index_path = CHARACTERS_DIR / "ref_index.json"
        if ref_index_path.exists():
            with open(ref_index_path) as f:
                char_ref_map = json.load(f)
        else:
            char_ref_map = {}
    else:
        char_ref_map = phase1_generate_characters(style_suffix)

    # Phase 1B: Scene 4-grid images
    phase1b_generate_scenes(style_suffix)

    # Phase 1C: Prop 3-view images
    phase1c_generate_props(style_suffix)

    # Phase 2: Generate storyboard images per episode
    total = {"images": 0, "failed": 0}

    print("\n" + "=" * 60)
    print("Phase 2: Generate Storyboard Images (MiniMax Image API)")
    print("=" * 60)

    for ep in range(start_ep, end_ep + 1):
        ep_num = f"EP{ep:02d}"
        ep_dir = EPISODES_DIR / ep_num
        if not ep_dir.exists():
            print(f"{ep_num} does not exist, skipping")
            continue

        result = process_episode(ep_dir, ep_num, style_suffix)
        if result:
            for k in total:
                total[k] += result[k]

    # Phase 3: Video generation
    video_results = []
    if not skip_video and not images_only:
        video_results = phase3_generate_videos(char_ref_map, start_ep, end_ep)

    generate_media_index(start_ep, end_ep)

    # Completion report
    print(f"\n{'='*60}")
    print(f"All done!")
    print(f"Character reference images: {sum(len(v) for v in char_ref_map.values())}")
    print(f"Storyboard images: {total['images']}")
    print(f"Videos: {sum(1 for v in video_results if v['status'] in ('generated', 'exists'))}")
    print(f"Storyboard failures: {total['failed']}")
    failed_videos = [v for v in video_results if v["status"] == "failed"]
    if failed_videos:
        print(f"Video failures: {len(failed_videos)}")
        for v in failed_videos:
            print(f"   - {v['video_id']}: {v.get('error', 'unknown')}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
