
import json
from pathlib import Path

from loguru import logger

import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Estimate ground coordinates from GT."
    )
    parser.add_argument("--image-width", type=int, default=960)
    parser.add_argument("--image-height", type=int, default=540)
    return parser.parse_args()


# MOT17 class mapping
CLASS_HEIGHTS = {
    1: ("Pedestrian", 1.70),
    3: ("Car", 1.50),
}

IMAGE_WIDTH = 960
IMAGE_CENTER_X = IMAGE_WIDTH / 2

COLUMN_COUNT = 17
FRAME_COL = 0
TRACK_ID_COL = 1
CLASS_COL = 2
X_COL = 13
Y_COL = 15


def estimate_ground_coordinates(annotation: dict, image_width: int) -> tuple[float, float]:
    class_id = annotation["class_id"]

    if class_id not in CLASS_HEIGHTS:
        raise ValueError(f"Unsupported class_id: {class_id}")

    _, real_height = CLASS_HEIGHTS[class_id]

    bbox_height = annotation["bbox_height"]

    if bbox_height <= 0:
        raise ValueError("Invalid bbox_height")

    foot_x = (
        annotation["bbox_left"]
        + annotation["bbox_width"] / 2
    )
    scale = real_height / bbox_height

    ground_x = (foot_x - image_width / 2) * scale
    ground_y = real_height / bbox_height

    return ground_x, ground_y


def convert_gt(annotations: list[dict], image_width: int) -> list[list]:
    rows = []

    for annotation in annotations:
        class_name, _ = CLASS_HEIGHTS[
            annotation["class_id"]
        ]

        ground_x, ground_y = estimate_ground_coordinates(
            annotation, image_width
        )

        row = [-1.0] * COLUMN_COUNT
        row[FRAME_COL] = annotation["frame"]
        row[TRACK_ID_COL] = annotation["track_id"]
        row[CLASS_COL] = class_name
        row[X_COL] = ground_x
        row[Y_COL] = ground_y

        rows.append(row)

    rows.sort(key=lambda row: (row[0], row[1]))

    if not rows:
        raise ValueError("No annotations provided")

    return rows


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent

    input_path = base_dir / "output" / "synthetic_gt.json"
    output_path = (
        base_dir / "output" / "synthetic_ground.txt"
    )

    with input_path.open(encoding="utf-8") as file:
        annotations = json.load(file)

    args = parse_args()
    rows = convert_gt(annotations, args.image_width)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        for row in rows:
            file.write(
                " ".join(str(value) for value in row) + "\n"
            )

    logger.success(
        "Converted {} annotations into ground coordinates: {}",
        len(rows),
        output_path,
    )
