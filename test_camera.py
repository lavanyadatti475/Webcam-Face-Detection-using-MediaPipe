import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

print("Camera opened:", cap.isOpened())

while True:
    success, frame = cap.read()

    print("Frame received:", success)

    if not success:
        print("Cannot read frame")
        break

    cv2.imshow("Camera Test", frame)

    key = cv2.waitKey(1)

    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()