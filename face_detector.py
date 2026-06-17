import mediapipe as mp

class FaceDetector:

    def __init__(self):

        self.detector = (
            mp.solutions.face_detection.FaceDetection(
                min_detection_confidence=0.5
            )
        )

    def detect(self, image):

        return self.detector.process(image)