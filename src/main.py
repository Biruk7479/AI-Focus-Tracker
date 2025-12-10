import cv2
import mediapipe as mp
from face_detector import FaceDetector

detector = FaceDetector()

def main():
    print("AI Study Focus Tracker - Initializing...")

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
            break

        # Face detection
        results = detector.detect(frame)

        if results.detections:
            for detection in results.detections:
                mp.solutions.drawing_utils.draw_detection(frame, detection)

        # ALWAYS show the frame
        cv2.imshow("AI Focus Tracker", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
