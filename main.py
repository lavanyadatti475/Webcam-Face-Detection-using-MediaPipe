from visualizer import (
    draw_face_box,
    draw_status
)

from tester import DetectionTester

import cv2
import mediapipe as mp

# Initialize webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Error: Cannot access webcam")
    exit()

# Initialize MediaPipe Face Detection
mp_face_detection = mp.solutions.face_detection

face_detection = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
)

# Initialize tester
tester = DetectionTester()

while True:

    success, frame = cap.read()

    if not success:
        print("Failed to read frame")
        break

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    # Process frame
    results = face_detection.process(rgb_frame)

    face_count = 0

    if results.detections:

        face_count = len(results.detections)

        for detection in results.detections:

            bbox = detection.location_data.relative_bounding_box

            h, w, _ = frame.shape

            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            width = int(bbox.width * w)
            height = int(bbox.height * h)

            # Confidence score
            confidence = int(
                detection.score[0] * 100
            )

            # Draw bounding box and confidence
            draw_face_box(
                frame,
                x,
                y,
                width,
                height,
                confidence
            )

    # Update tester
    tester.update(face_count > 0)

    # Draw status
    draw_status(
        frame,
        face_count
    )

    # Display detection rate
    accuracy = tester.get_accuracy()

    cv2.putText(
        frame,
        f"Detection Rate: {accuracy:.2f}%",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    cv2.imshow(
        "Webcam Face Detection using MediaPipe",
        frame
    )

    # Press ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()