#!/usr/bin/env python3
"""
Batch submit short drama video generation tasks to MiniMax API.
Part of the submit-anime-project skill.
Usage: python3 submit_project.py [project_dir] [--retry-failed]
"""
import base64
import json
import os
import time
import sys
from pathlib import Path
import requests


def minimax_headers(api_key: str):
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }


def submit_video_generation(api_host: str, api_key: str, task: dict) -> str:
    """Submit a single video generation task. Returns task_id."""
    url = f"{api_host}/v1/video_generation"
    resp = requests.post(url, headers=minimax_headers(api_key), json=task, timeout=60)
    resp.raise_for_status()
    data = resp.json()
    if data.get("code") != 0:
        raise RuntimeError(f"Submission failed: {data}")
    return data["task_id"]


def poll_video_result(api_host: str, api_key: str, task_id: str, timeout_minutes: int = 30) -> dict:
    """Poll until task completes. Returns result dict."""
    url = f"{api_host}/v1/query/video_generation"
    deadline = time.time() + timeout_minutes * 60

    while time.time() < deadline:
        time.sleep(10)
        resp = requests.get(url, headers=minimax_headers(api_key), params={"task_id": task_id}, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        status = data.get("status", "")
        if status == "Success":
            return data
        elif status == "Failed":
            raise RuntimeError(f"Generation failed: {data.get('message', data)}")
        print(f"  Polling {task_id[:16]}...")

    raise TimeoutError(f"Video generation timed out: {task_id}")


def download_video(url: str, output_path: str) -> bool:
    """Download video file."""
    try:
        resp = requests.get(url, timeout=300)
        resp.raise_for_status()
        with open(output_path, "wb") as f:
            f.write(resp.content)
        print(f"  Downloaded: {Path(output_path).name}")
        return True
    except Exception as e:
        print(f"  Download failed: {e}")
        return False


def build_video_prompt(part: dict, ep_config: dict) -> str:
    """Build video prompt from storyboard part config."""
    grids = part.get("storyboard_9grid", [])
    ep_title = ep_config.get("episode_title", "")

    grid_descs = []
    for g in grids:
        desc = (
            f"Shot {g['grid_number']} ({g['time_start']}s-{g['time_end']}s): "
            f"{g.get('scene_description', '')}. "
            f"Camera: {g.get('camera', {}).get('type', 'medium shot')}, "
            f"{g.get('camera', {}).get('movement', 'static')}, "
            f"{g.get('camera', {}).get('angle', 'eye level')}. "
            f"Mood: {g.get('atmosphere', '')}."
        )
        if g.get("dialogue", {}).get("text"):
            desc += f" Dialogue: \"{g['dialogue']['text']}\" ({g['dialogue'].get('emotion', 'neutral')})"
        grid_descs.append(desc)

    prompt = (
        f"Generate a high quality cinematic video: {ep_title}. "
        f"No subtitles, no text, no watermarks. "
        f"Continuous single scene, full screen, no split panels. "
        f"16:9 aspect ratio. Cinematic quality. "
        f"Follow this shot sequence:\n"
        + "\n".join(grid_descs) + "\n"
        f"Overall atmosphere: {part.get('atmosphere', {}).get('overall_mood', '')}. "
        f"Background music mood: {part.get('bgm', {}).get('mood', '')}."
    )
    return prompt


def main():
    project_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    retry_only = "--retry-failed" in sys.argv

    # Load metadata
    with open(project_dir / "metadata.json") as f:
        meta = json.load(f)

    # Load API config
    config_path = project_dir.parent.parent / ".config" / "api_keys.json"
    with open(config_path) as f:
        config = json.load(f)

    api_key = config["minimax_api_key"]
    api_host = config.get("minimax_api_host", "https://api.minimax.chat")
    video_model = config.get("minimax_video_model", "hailuo-02")

    episodes_dir = project_dir / "episodes"

    report = {
        "project_id": meta["project_id"],
        "total_tasks": 0,
        "completed_tasks": 0,
        "failed_tasks": 0,
        "task_ids": [],
        "failed_items": []
    }

    # Scan all episodes
    ep_dirs = sorted(episodes_dir.glob("EP*"))
    for ep_dir in ep_dirs:
        config_path = ep_dir / "storyboard_config.json"
        if not config_path.exists():
            continue

        with open(config_path) as f:
            ep_config = json.load(f)

        for part_key in ["part_a", "part_b"]:
            part = ep_config.get(part_key)
            if not part:
                continue

            video_id = part["video_id"]
            video_path = ep_dir / f"{video_id}.mp4"

            # Check for existing
            if retry_only and video_path.exists():
                print(f"Skipping (exists): {video_id}")
                continue
            elif video_path.exists():
                print(f"Already exists: {video_id}")
                report["completed_tasks"] += 1
                report["task_ids"].append(f"cached_{video_id}")
                continue

            # Check storyboard image
            storyboard_path = ep_dir / f"{video_id}_storyboard.png"
            if not storyboard_path.exists():
                print(f"Missing storyboard: {video_id}")
                continue

            # Build task
            import base64
            with open(storyboard_path, "rb") as f:
                sb_b64 = base64.b64encode(f.read()).decode()

            prompt = build_video_prompt(part, ep_config)
            task = {
                "model": video_model,
                "prompt": prompt,
                "first_frame_image": f"data:image/png;base64,{sb_b64}",
                "duration": min(part.get("duration_seconds", 15), 10),
                "aspect_ratio": "16:9"
            }

            print(f"\nSubmitting: {video_id}")
            try:
                task_id = submit_video_generation(api_host, api_key, task)
                report["task_ids"].append(task_id)
                result = poll_video_result(api_host, api_key, task_id)

                download_url = result.get("file", {}).get("download_url", "")
                if download_url:
                    download_video(download_url, str(video_path))
                    report["completed_tasks"] += 1
                else:
                    raise RuntimeError("No download URL")
            except Exception as e:
                print(f"  Failed: {e}")
                report["failed_tasks"] += 1
                report["failed_items"].append({"video_id": video_id, "error": str(e)})

            report["total_tasks"] += 1
            time.sleep(5)

    # Write report
    report_path = project_dir / "submission_report.json"
    with open(report_path, "w") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"\nDone: {report['completed_tasks']}/{report['total_tasks']} succeeded")


if __name__ == "__main__":
    main()
