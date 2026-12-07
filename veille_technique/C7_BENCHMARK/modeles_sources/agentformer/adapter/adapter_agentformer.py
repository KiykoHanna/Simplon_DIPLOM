
import json
from pathlib import Path

import numpy as np
from loguru import logger

from adapter.data_models import AgentFormerInput


COLUMN_COUNT = 17

FRAME_COL = 0
TRACK_ID_COL = 1
CLASS_COL = 2
X_COL = 13
Y_COL = 15


def convert_annotations(
    annotations: list[dict],
    class_mapping: dict[int, str],
) -> np.ndarray:
    """Convert API annotations to AgentFormer trajectory format."""
    if not annotations:
        raise ValueError("No annotations provided.")

    rows = []

    for annotation in annotations:
        class_id = annotation.get("class_id")

        if class_id is None:
            raise ValueError("Annotation has no class_id.")

        class_name = class_mapping.get(class_id)

        if class_name is None:
            raise ValueError(
                f"Unknown class_id: {class_id}"
            )

        if class_name != "Pedestrian":
            raise ValueError(
                f"Unsupported AgentFormer class: {class_name}"
            )

        left = float(annotation["bbox_left"])
        top = float(annotation["bbox_top"])
        width = float(annotation["bbox_width"])
        height = float(annotation["bbox_height"])

        if width <= 0 or height <= 0:
            raise ValueError("Invalid bounding box dimensions.")

        row = [-1] * COLUMN_COUNT
        row[FRAME_COL] = int(annotation["frame"])
        row[TRACK_ID_COL] = int(annotation["track_id"])
        row[CLASS_COL] = class_name
        row[X_COL] = left + width / 2
        row[Y_COL] = top + height

        rows.append(row)

    data = np.array(rows, dtype=object)

    order = np.lexsort((
        data[:, TRACK_ID_COL].astype(int),
        data[:, FRAME_COL].astype(int),
    ))

    return data[order]


def convert_json_file(
    input_path: str | Path,
    output_path: str | Path,
    class_mapping: dict[int, str],
) -> None:
    """Local utility for testing the adapter with a JSON file."""
    input_path = Path(input_path)
    output_path = Path(output_path)

    with input_path.open(encoding="utf-8") as file:
        annotations = json.load(file)

    data = convert_annotations(annotations, class_mapping)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    np.savetxt(output_path, data, fmt="%s", delimiter=" ")

    logger.success(
        "Converted {} annotations to {}",
        len(data),
        output_path,
    )


def prepare_input(
    model_input: AgentFormerInput,
) -> np.ndarray:
    """Validate and prepare AgentFormer trajectory input."""
    metadata = model_input.metadata

    if metadata.width <= 0 or metadata.height <= 0:
        raise ValueError("Invalid image dimensions.")

    if metadata.fps <= 0 or metadata.frame_count <= 0:
        raise ValueError("Invalid sequence metadata.")

    if model_input.observation_length <= 0:
        raise ValueError("Observation length must be positive.")

    if model_input.prediction_horizon <= 0:
        raise ValueError("Prediction horizon must be positive.")

    if model_input.frame_interval != 1:
        raise NotImplementedError(
            "Frame intervals other than 1 are not supported yet."
        )

    data = convert_annotations(
        model_input.annotations,
        model_input.class_mapping,
    )

    if np.any(data[:, FRAME_COL].astype(int) > metadata.frame_count):
        raise ValueError("Annotation frame exceeds sequence length.")

    logger.info(
        "Prepared {} annotations for sequence {}",
        len(data),
        metadata.sequence_id,
    )

    return data


if __name__ == "__main__":
    adapter_dir = Path(__file__).resolve().parent

    convert_json_file(
        adapter_dir / "output" / "response_exemple.json",
        adapter_dir / "output" / "real_agentformer.txt",
        {1: "Pedestrian"},
    )
