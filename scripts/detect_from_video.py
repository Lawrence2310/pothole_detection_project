"""Run pothole detection on video or webcam input."""

import cv2


def detect_video(source=0):
    print("Starting video detection...")
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        raise RuntimeError("Unable to open video source")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Pothole Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    detect_video()
