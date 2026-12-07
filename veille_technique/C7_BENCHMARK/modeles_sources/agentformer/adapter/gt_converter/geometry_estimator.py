
from collections import defaultdict
from statistics import median

from loguru import logger


def estimate_geometry(annotations: list[dict]) -> dict:
    by_class = defaultdict(list)

    for item in annotations:
        class_id = item["class_id"]

        if class_id is None:
            continue

        bbox_height = item["bbox_height"]
        foot_y = item["bbox_top"] + bbox_height

        if bbox_height <= 0:
            continue

        by_class[class_id].append({
            "height": bbox_height,
            "foot_y": foot_y,
        })

    results = {}

    for class_id, detections in sorted(by_class.items()):
        heights = [item["height"] for item in detections]
        positions = [item["foot_y"] for item in detections]

        result = {
            "count": len(detections),
            "median_bbox_height": median(heights),
            "min_bbox_height": min(heights),
            "max_bbox_height": max(heights),
            "median_foot_y": median(positions),
            "min_foot_y": min(positions),
            "max_foot_y": max(positions),
        }

        results[class_id] = result

        logger.info(
            "Class {} | count={} | median height={:.2f} px | "
            "height range={:.2f}..{:.2f} px | "
            "foot Y range={:.2f}..{:.2f} px",
            class_id,
            result["count"],
            result["median_bbox_height"],
            result["min_bbox_height"],
            result["max_bbox_height"],
            result["min_foot_y"],
            result["max_foot_y"],
        )

    return results
