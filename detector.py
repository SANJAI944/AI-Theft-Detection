"""Webcam person detection with optional Telegram photo alerts."""

import os
import time

CONFIDENCE = 0.60
COOLDOWN = 120


def alert_due(detected, last_alert, now):
    return detected and (last_alert is None or now - last_alert >= COOLDOWN)


def send_photo(token, chat_id, jpeg):
    import requests

    try:
        response = requests.post(
            f"https://api.telegram.org/bot{token}/sendPhoto",
            data={"chat_id": chat_id, "caption": "Person detected. Please review."},
            files={"photo": ("alert.jpg", jpeg, "image/jpeg")},
            timeout=10,
        )
        return response.ok and response.json().get("ok") is True
    except (requests.RequestException, ValueError):
        # Exceptions may include the bot token in the request URL.
        return False


def main():
    import cv2
    from ultralytics import YOLO

    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if bool(token) != bool(chat_id):
        raise SystemExit("Set both Telegram variables or leave both unset.")
    print("Telegram photo alerts enabled." if token else "Local preview only.")
    model = YOLO("yolov8n.pt")
    camera = cv2.VideoCapture(0)
    last_alert = None
    try:
        if not camera.isOpened():
            raise SystemExit("Cannot open webcam. Check camera access.")
        while True:
            ok, frame = camera.read()
            if not ok:
                raise SystemExit("Cannot read webcam frame.")
            # COCO category 0 is person.
            result = model(frame, classes=[0], conf=CONFIDENCE, verbose=False)[0]
            annotated = result.plot()
            now = time.monotonic()
            if alert_due(len(result.boxes) > 0, last_alert, now):
                last_alert = now
                print("Person detected.")
                if token:
                    encoded, image = cv2.imencode(".jpg", annotated)
                    if not encoded or not send_photo(token, chat_id, image.tobytes()):
                        print("Photo alert failed. Check Telegram settings and network.")
            cv2.imshow("AI Theft Detection | Person monitor", annotated)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
