from ultralytics import YOLO


class ObjectDetector:
    def __init__(self, model_path: str = "yolo11n.pt", conf: float = 0.5, classes: list[int] | None = None):
        self.model = YOLO(model_path)
        self.conf = conf
        self.classes = classes

    def detect_and_track(self, frame):
        results = self.model.track(frame, persist=True, conf=self.conf, classes=self.classes, verbose=False)
        boxes = results[0].boxes
        if boxes is None or boxes.id is None:
            return []
        xyxy = boxes.xyxy.cpu().numpy().astype(int)
        ids = boxes.id.int().cpu().tolist()
        confs = boxes.conf.cpu().tolist()
        return [
            (track_id, conf, int(x1), int(y1), int(x2), int(y2))
            for track_id, conf, (x1, y1, x2, y2) in zip(ids, confs, xyxy)
        ]
