
from data.preprocessor import preprocess


class AgentFormerSequenceGenerator:
    def __init__(self, data_root, seq_name, cfg, log):
        self.split = "test"
        self.phase = "testing"
        self.preprocessor = preprocess(
            data_root,
            seq_name,
            cfg,
            log,
            split=self.split,
            phase=self.phase,
        )

        self.frame_skip = cfg.get("frame_skip", 1)
        self.min_past_frames = cfg.min_past_frames
        self.min_future_frames = cfg.min_future_frames

        self.num_total_samples = (
            self.preprocessor.num_fr
            - (
                self.min_past_frames
                + self.min_future_frames
                - 1
            ) * self.frame_skip
        )

        if self.num_total_samples <= 0:
            raise ValueError(
                "Sequence is too short for AgentFormer."
            )

        self.index = 0

    def is_epoch_end(self):
        if self.index >= self.num_total_samples:
            self.index = 0
            return True
        return False

    def __call__(self):
        frame = (
            self.index
            + (self.min_past_frames - 1) * self.frame_skip
            + self.preprocessor.init_frame
        )

        self.index += 1
        return self.preprocessor(frame)
