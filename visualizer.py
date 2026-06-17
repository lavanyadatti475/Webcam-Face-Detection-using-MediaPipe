import cv2

def draw_face_box(frame, x, y, w, h, confidence):

    cv2.rectangle(
        frame,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"{confidence}%",
        (x, y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )


def draw_status(frame, face_count):

    if face_count == 0:
        text = "Candidate Absent"
        color = (0, 0, 255)

    elif face_count == 1:
        text = "Candidate Present"
        color = (0, 255, 0)

    else:
        text = "Multiple Candidates Detected"
        color = (0, 0, 255)

    cv2.putText(
        frame,
        text,
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    cv2.putText(
        frame,
        f"Faces Detected: {face_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )