# Smart Vision Counter

Real-time Computer Vision application for person detection, tracking, unique visitor counting, privacy blurring, and non-blocking event logging.

## Features
- **Webcam streaming** via Python generator (`yield`) with guaranteed resource cleanup (`camera.py`).
- **Object detection & tracking** powered by YOLO11 with persistent `track_id` (`detector.py`).
- **Unique visitor counter** using `set` for $O(1)$ deduplication.
- **Privacy blur mode** (NumPy `np.clip` ROI + `cv2.GaussianBlur`).
- **Smoothed FPS counter** & execution timer decorator (`utils.py`).
- **Non-blocking logging** via `queue.Queue` + `QueueListener` background thread (`logger.py`).

## Controls
- `b` — toggle privacy blur on detected people
- `r` — reset unique counter
- `q` — quit

## Quick Start
```bash
pip install -r requirements.txt
python main.py
```
