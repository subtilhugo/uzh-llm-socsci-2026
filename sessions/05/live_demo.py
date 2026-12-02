"""Live webcam demo for slide "Two Things a Machine Does in a Second".

Objects (YOLO, 80 everyday things) with their boxes; faces (YuNet) in green on top.
Run:   pip install ultralytics opencv-python
       python live_demo.py            # q to quit, f to toggle faces
The first run downloads yolov8n.pt (6 MB) and the YuNet face model (230 KB).
macOS will ask once for camera access for your terminal.
"""
import os
import urllib.request

import cv2
from ultralytics import YOLO

YUNET = "face_detection_yunet_2023mar.onnx"
YUNET_URL = ("https://media.githubusercontent.com/media/opencv/opencv_zoo/main/"
             "models/face_detection_yunet/face_detection_yunet_2023mar.onnx")
if not os.path.exists(YUNET):
    urllib.request.urlretrieve(YUNET_URL, YUNET)

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)
ok, frame = cap.read()
h, w = frame.shape[:2]
faces_on = True
detector = cv2.FaceDetectorYN.create(YUNET, "", (w, h), 0.6)

while ok:
    out = model(frame, conf=0.4, verbose=False)[0].plot(line_width=3)
    if faces_on:
        _, faces = detector.detect(frame)
        for f in faces if faces is not None else []:
            x, y, bw, bh = map(int, f[:4])
            cv2.rectangle(out, (x, y), (x + bw, y + bh), (40, 200, 40), 3)
            cv2.putText(out, f"face {f[-1]:.2f}", (x, max(20, y - 8)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (40, 200, 40), 2)
    cv2.imshow("What the machine sees (q to quit, f for faces)", out)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord("f"):
        faces_on = not faces_on
    ok, frame = cap.read()

cap.release()
cv2.destroyAllWindows()
