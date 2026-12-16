import cv2
import numpy as np

from camera import Camera
from config import Config
from detector import ObjectDetector
from logger import setup_logger
from utils import FPSCounter


def main() -> None:
    cfg = Config()
    my_camera = Camera(cfg.source)
    detector = ObjectDetector(
        model_path=cfg.model_path,
        conf=cfg.conf_threshold,
        classes=[0],  # 0 = person в COCO
    )
    logger, listener = setup_logger("events.log")
    frames = my_camera.frame()
    fps_counter = FPSCounter()
    id_counter: set[int] = set()
    blur_mode = False

    try:
        for frame in frames:
            h, w = frame.shape[:2]
            detections = detector.detect_and_track(frame)

            for track_id, conf, x1, y1, x2, y2 in detections:
                if track_id not in id_counter:
                    id_counter.add(track_id)
                    logger.info("New person detected: track_id=%s (conf=%.2f)", track_id, conf)

                if blur_mode:
                    x1, x2 = np.clip([x1, x2], 0, w)
                    y1, y2 = np.clip([y1, y2], 0, h)
                    if x2 > x1 and y2 > y1:
                        roi = frame[y1:y2, x1:x2]
                        frame[y1:y2, x1:x2] = cv2.GaussianBlur(roi, (51, 51), 0)

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    f"ID {track_id} ({conf:.2f})",
                    (x1, max(y1 - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                )

            fps = fps_counter.update()
            cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            cv2.putText(frame, f"Unique: {len(id_counter)}", (10, 65), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.imshow("Camera", frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("r"):
                id_counter.clear()
            elif key == ord("q"):
                break
            elif key == ord("b"):
                blur_mode = not blur_mode
    finally:
        frames.close()
        cv2.destroyAllWindows()
        listener.stop()


if __name__ == "__main__":
    main()
