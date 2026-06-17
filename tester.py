class DetectionTester:

    def __init__(self):

        self.total_frames = 0
        self.detected_frames = 0

    def update(self, face_detected):

        self.total_frames += 1

        if face_detected:
            self.detected_frames += 1

    def get_accuracy(self):

        if self.total_frames == 0:
            return 0

        return (
            self.detected_frames /
            self.total_frames
        ) * 100