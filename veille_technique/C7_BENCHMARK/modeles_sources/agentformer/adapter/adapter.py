
import tempfile
from pathlib import Path

import numpy as np

from adapter.adapter_agentformer import prepare_input
from adapter.data_models import AgentFormerInput
from adapter.inference import predict_sequence
from adapter.sequence_generator import AgentFormerSequenceGenerator


class AdapterAgentFormer:
    """Adapter connecting external GT data to AgentFormer."""

    def __init__(self, model, cfg, log):
        self.model = model
        self.cfg = cfg
        self.log = log

    def predict(
        self,
        model_input: AgentFormerInput,
    ) -> list[dict]:
        """Prepare GT, run inference and return predictions."""
        if model_input.observation_length != self.cfg.past_frames:
            raise ValueError(
                "Observation length does not match AgentFormer config."
            )

        if model_input.prediction_horizon != self.cfg.future_frames:
            raise ValueError(
                "Prediction horizon does not match AgentFormer config."
            )

        frame_skip = self.cfg.get("frame_skip", 1)

        if model_input.frame_interval != frame_skip:
            raise ValueError(
                "Frame interval does not match AgentFormer config."
            )

        data = prepare_input(model_input)

        with tempfile.TemporaryDirectory() as temp_dir:
            dataset_dir = Path(temp_dir) / self.cfg.dataset
            dataset_dir.mkdir(parents=True)

            seq_name = "api_sequence"
            gt_path = dataset_dir / f"{seq_name}.txt"

            np.savetxt(
                gt_path,
                data,
                fmt="%s",
                delimiter=" ",
            )

            generator = AgentFormerSequenceGenerator(
                temp_dir,
                seq_name,
                self.cfg,
                self.log,
            )

            predictions = predict_sequence(
                self.model,
                generator,
                self.cfg,
            )

            for prediction in predictions:
                prediction["sequence_id"] = (
                    model_input.metadata.sequence_id
                )
                prediction["sequence"] = (
                    model_input.metadata.sequence_name
                )

            return predictions