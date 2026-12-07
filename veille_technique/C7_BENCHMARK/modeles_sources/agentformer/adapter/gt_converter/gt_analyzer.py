
import json
from collections import defaultdict
from pathlib import Path
from statistics import median

from loguru import logger

from geometry_estimator import estimate_geometry


def analyze_gt(input_path: Path) -> None:
    with input_path.open(encoding="utf-8") as file:
        annotations = json.load(file)

    if not annotations:
        raise ValueError("GT file is empty.")

    objects = defaultdict(list)
    classes = defaultdict(int)
    frames = set()

    for item in annotations:
        track_id = item["track_id"]
        class_id = item["class_id"]

        width = item["bbox_width"]
        height = item["bbox_height"]
        left = item["bbox_left"]
        top = item["bbox_top"]

        center_x = left + width / 2
        foot_y = top + height

        objects[track_id].append({
            "frame": item["frame"],
            "class_id": class_id,
            "width": width,
            "height": height,
            "center_x": center_x,
            "foot_y": foot_y,
        })

        classes[class_id] += 1
        frames.add(item["frame"])

    logger.info("Annotations: {}", len(annotations))
    logger.info("Frames: {}", len(frames))
    logger.info("Tracks: {}", len(objects))

    for class_id, count in sorted(classes.items()):
        logger.info("Class {}: {} annotations", class_id, count)

    for track_id, detections in sorted(objects.items()):
        widths = [item["width"] for item in detections]
        heights = [item["height"] for item in detections]
        positions_x = [item["center_x"] for item in detections]
        positions_y = [item["foot_y"] for item in detections]

        logger.info(
            "Track {} | class={} | frames={} | "
            "bbox width={:.1f}..{:.1f} px | "
            "bbox height={:.1f}..{:.1f} px | "
            "foot X={:.1f}..{:.1f} | "
            "foot Y={:.1f}..{:.1f}",
            track_id,
            detections[0]["class_id"],
            len(detections),
            min(widths),
            max(widths),
            min(heights),
            max(heights),
            min(positions_x),
            max(positions_x),
            min(positions_y),
            max(positions_y),
        )

    logger.info("Analyzing perspective indicators...")
    estimate_geometry(annotations)


if __name__ == "__main__":
    script_dir = Path(__file__).resolve().parent
    input_path = (
        script_dir.parent / "output" / "response_exemple.json"
    )

    analyze_gt(input_path)
