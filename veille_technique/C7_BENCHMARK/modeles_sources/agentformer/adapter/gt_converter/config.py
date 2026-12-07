
from dataclasses import dataclass, field


@dataclass
class GTConverterConfig:
    image_width: int = 960
    image_height: int = 540

    class_heights: dict[int, float] = field(
        default_factory=lambda: {
            1: 1.70,  # Pedestrian
            2: 1.50,  # Car
        }
    )

    class_widths: dict[int, float] = field(
        default_factory=lambda: {
            1: 0.50,  # Pedestrian
            2: 1.80,  # Car
        }
    )

    coordinate_unit: str = "relative"
