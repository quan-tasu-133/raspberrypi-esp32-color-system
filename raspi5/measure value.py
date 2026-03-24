from picamera2 import Picamera2
import cv2
import numpy as np

picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": (640, 480)})
picam2.configure(config)
picam2.start()

while True:
    frame = picam2.capture_array()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    h, w, _ = frame.shape
    cx, cy = w // 2, h // 2

    pixel = hsv[cy, cx]
    H, S, V = int(pixel[0]), int(pixel[1]), int(pixel[2])

    cv2.circle(frame, (cx, cy), 6, (0, 255, 0), -1)

    text = f"H:{H} S:{S} V:{V}"
    cv2.putText(frame, text, (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0, 255, 0), 2)

    cv2.imshow("COLOR DEBUG", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()