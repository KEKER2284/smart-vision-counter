from dataclasses import dataclass

@dataclass(slots=True)
class Config:
    source: int | str = 0
    model_path: str = "yolo11n.pt"
    conf_threshold: float = 0.5
    line_y_ratio: float = 0.5