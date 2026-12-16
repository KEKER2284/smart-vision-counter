import cv2


class Camera:
    def __init__(self, source: int | str = 0):
        self.source = source

    def frame(self):
        camera = cv2.VideoCapture(self.source)
        try:
            while True:
                ret,frame = camera.read()
                if not ret:
                    break
                yield frame 
        finally:
            camera.release()

      