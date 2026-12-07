
import torch
from loguru import logger


def predict_sequence(model, generator, cfg):
    """Run AgentFormer and return unified trajectory predictions."""
    predictions = []

    with torch.no_grad():
        while not generator.is_epoch_end():
            data = generator()

            if data is None:
                continue

            model.set_data(data)

            sample_motion, _ = model.inference(
                mode="infer",
                sample_num=cfg.sample_k,
                need_weights=False,
            )

            sample_motion = (
                sample_motion.transpose(0, 1).contiguous()
                * cfg.traj_scale
            )

            for sample_id, sample in enumerate(sample_motion):
                for agent_index, track_id in enumerate(
                    data["valid_id"]
                ):
                    for future_index in range(cfg.future_frames):
                        position = sample[
                            agent_index, future_index
                        ].cpu().tolist()

                        frame = (
                            data["frame"]
                            + (future_index + 1)
                            * generator.frame_skip
                        )

                        predictions.append({
                            "sequence": data["seq"],
                            "track_id": int(track_id),
                            "frame": int(frame),
                            "x": float(position[0]),
                            "y": float(position[1]),
                            "sample_id": sample_id,
                        })

    logger.info(
        "Generated {} trajectory points",
        len(predictions),
    )

    return predictions
