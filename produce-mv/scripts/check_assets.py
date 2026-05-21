#!/usr/bin/env python3
"""
Asset completeness checker for MV projects.
Part of the produce-mv skill.
Checks that all character/scene/prop assets referenced in the project have reference images.
"""
import json
import re
from pathlib import Path


def parse_character_bible(bible_path: Path) -> list:
    """Parse character_bible.md, return list of character dicts."""
    with open(bible_path, "r", encoding="utf-8") as f:
        content = f.read()
    blocks = re.split(r'### 角色\d+[：:]', content)
    names = re.findall(r'### 角色\d+[：:]\s*(.+)', content)
    characters = []
    for i, block in enumerate(blocks[1:]):
        name = names[i].strip().split('（')[0].strip() if i < len(names) else f"Character_{i+1}"
        characters.append({"name": name, "block": block})
    return characters


def parse_scene_bible(bible_path: Path) -> list:
    """Parse scene_bible.md, return list of scene dicts."""
    with open(bible_path, "r", encoding="utf-8") as f:
        content = f.read()
    blocks = re.split(r'## 场景\d+[：:]', content)
    names = re.findall(r'## 场景\d+[：:]\s*(.+)', content)
    scenes = []
    for i, block in enumerate(blocks[1:]):
        name = names[i].strip() if i < len(names) else f"scene_{i+1:02d}"
        id_match = re.search(r'场景ID[：:]\s*(\S+)', block)
        scene_id = id_match.group(1) if id_match else f"scene_{i+1:02d}"
        scenes.append({"name": name, "id": scene_id, "block": block})
    return scenes


def parse_prop_bible(bible_path: Path) -> list:
    """Parse prop_bible.md, return list of prop dicts."""
    with open(bible_path, "r", encoding="utf-8") as f:
        content = f.read()
    blocks = re.split(r'## 道具\d+[：:]', content)
    names = re.findall(r'## 道具\d+[：:]\s*(.+)', content)
    props = []
    for i, block in enumerate(blocks[1:]):
        name = names[i].strip() if i < len(names) else f"prop_{i+1:02d}"
        id_match = re.search(r'道具ID[：:]\s*(\S+)', block)
        prop_id = id_match.group(1) if id_match else f"prop_{i+1:02d}"
        props.append({"name": name, "id": prop_id, "block": block})
    return props


def check_asset_completeness(project_dir: Path) -> dict:
    """
    Check all assets in a project.
    Returns dict with missing/pending/ready status per asset type.
    """
    missing = {"characters": [], "scenes": [], "props": []}
    pending = {"characters": [], "scenes": [], "props": []}

    # Check characters
    char_bible = project_dir / "characters" / "character_bible.md"
    if char_bible.exists():
        char_ref_index = project_dir / "characters" / "ref_index.json"
        ref_index = {}
        if char_ref_index.exists():
            with open(char_ref_index) as f:
                ref_index = json.load(f)

        characters = parse_character_bible(char_bible)
        for char in characters:
            ref_path = project_dir / "characters" / f"{char['name']}_ref.png"
            if char['name'] in ref_index and ref_index[char['name']]:
                # Has entries in index
                entry = ref_index[char['name']]
                if isinstance(entry, list) and entry:
                    continue  # Has reference files
            elif ref_path.exists():
                continue  # File exists
            # Check for pending status
            if char_ref_index.exists():
                with open(char_ref_index) as f:
                    ri = json.load(f)
                    if char['name'] in ri and ri[char['name']].get("status") == "pending":
                        pending["characters"].append(char)
                        continue
            missing["characters"].append(char)

    # Check scenes
    scene_bible = project_dir / "scenes" / "scene_bible.md"
    if scene_bible.exists():
        scenes = parse_scene_bible(scene_bible)
        for scene in scenes:
            ref_path = project_dir / "scenes" / f"{scene['id']}_ref.png"
            scene_ref_index = project_dir / "scenes" / "ref_index.json"
            if scene_ref_index.exists():
                with open(scene_ref_index) as f:
                    ri = json.load(f)
                    if scene['id'] in ri and ri[scene['id']].get("status") == "pending":
                        pending["scenes"].append(scene)
                        continue
                    elif scene['id'] in ri:
                        continue
            if not ref_path.exists():
                missing["scenes"].append(scene)

    # Check props
    prop_bible = project_dir / "props" / "prop_bible.md"
    if prop_bible.exists():
        props = parse_prop_bible(prop_bible)
        for prop in props:
            ref_path = project_dir / "props" / f"{prop['id']}_ref.png"
            prop_ref_index = project_dir / "props" / "ref_index.json"
            if prop_ref_index.exists():
                with open(prop_ref_index) as f:
                    ri = json.load(f)
                    if prop['id'] in ri and ri[prop['id']].get("status") == "pending":
                        pending["props"].append(prop)
                        continue
                    elif prop['id'] in ri:
                        continue
            if not ref_path.exists():
                missing["props"].append(prop)

    return {"missing": missing, "pending": pending}


def print_asset_report(project_dir: Path):
    """Print human-readable asset completeness report."""
    result = check_asset_completeness(project_dir)
    missing = result["missing"]
    pending = result["pending"]

    print(f"\nAsset Completeness Report: {project_dir.name}")
    print("=" * 50)

    if not any(missing[k] for k in missing) and not any(pending[k] for k in pending):
        print("All assets are ready.")
        return

    if any(missing[k] for k in missing):
        print("\nMissing assets (no reference image):")
        if missing["characters"]:
            print(f"  Characters ({len(missing['characters'])}):")
            for c in missing["characters"]:
                print(f"    - {c['name']}")
        if missing["scenes"]:
            print(f"  Scenes ({len(missing['scenes'])}):")
            for s in missing["scenes"]:
                print(f"    - {s['id']} ({s['name']})")
        if missing["props"]:
            print(f"  Props ({len(missing['props'])}):")
            for p in missing["props"]:
                print(f"    - {p['id']} ({p['name']})")

    if any(pending[k] for k in pending):
        print("\nPending assets (user will provide later):")
        if pending["characters"]:
            print(f"  Characters: {', '.join(c['name'] for c in pending['characters'])}")
        if pending["scenes"]:
            print(f"  Scenes: {', '.join(s['id'] for s in pending['scenes'])}")
        if pending["props"]:
            print(f"  Props: {', '.join(p['id'] for p in pending['props'])}")


if __name__ == "__main__":
    import sys
    project_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    print_asset_report(project_dir)
