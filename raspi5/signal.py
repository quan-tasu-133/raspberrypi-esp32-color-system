from picamera2 import Picamera2
import cv2
import numpy as np
import serial
import time

ser = serial.Serial('/dev/serial0', 115200, timeout=1)
time.sleep(2)

picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": (640, 480)})
picam2.configure(config)
picam2.start()

THRESHOLD = 8000
last_sent = ""
last_time = time.time()

kernel = np.ones((5,5), np.uint8)

while True:
    frame = picam2.capture_array()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # ===== RED =====
    lower_r1 = np.array([0,0,0])
    upper_r1 = np.array([0,0,0])
    lower_r2 = np.array([0,0,0])
    upper_r2 = np.array([0,0,0])
    mask_r = cv2.inRange(hsv, lower_r1, upper_r1) | cv2.inRange(hsv, lower_r2, upper_r2)

    # ===== BLUE =====
    lower_b = np.array([0,0,0])
    upper_b = np.array([0,0,0])
    mask_b = cv2.inRange(hsv, lower_b, upper_b)

    # ===== YELLOW =====
    lower_y = np.array([0,0,0])
    upper_y = np.array([0,0,0])
    mask_y = cv2.inRange(hsv, lower_y, upper_y)

    # ===== PURPLE =====
    lower_p = np.array([0,0,0])
    upper_p = np.array([0,0,0])
    mask_p = cv2.inRange(hsv, lower_p, upper_p)

    mask_r = cv2.morphologyEx(mask_r, cv2.MORPH_OPEN, kernel)
    mask_b = cv2.morphologyEx(mask_b, cv2.MORPH_OPEN, kernel)
    mask_y = cv2.morphologyEx(mask_y, cv2.MORPH_OPEN, kernel)
    mask_p = cv2.morphologyEx(mask_p, cv2.MORPH_OPEN, kernel)

    pr = cv2.countNonZero(mask_r)
    pb = cv2.countNonZero(mask_b)
    py = cv2.countNonZero(mask_y)
    pp = cv2.countNonZero(mask_p)

    detected = "N"

    if pr > THRESHOLD:
        detected = "R"
    elif pb > THRESHOLD:
        detected = "B"
    elif py > THRESHOLD:
        detected = "Y"
    elif pp > THRESHOLD:
        detected = "P"

    if detected != last_sent and (time.time() - last_time) > 0.2:
        ser.write(detected.encode())
        print("Sent:", detected)
        last_sent = detected
        last_time = time.time()

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

picam2.stop()
ser.close()
cv2.destroyAllWindows()