import time 
from functools import wraps


def miasure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args , **kwargs)
        duration = time.perf_counter() - start 
        print(f"[TIMER] '{func.__name__}' work {duration:.4f} sek")
        return result 
    return wrapper

class FPSCounter():
    def __init__(self):
        self.prev_time = time.perf_counter()
        self.fps = 0.0

    def update(self):
        now = time.perf_counter()
        dt = now - self.prev_time
        self.prev_time = now
        if dt > 0 :
            inst_fps = 1.0 / dt
            self.fps = 0.9 * self.fps + 0.1 * inst_fps
        return self.fps
