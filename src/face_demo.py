import cv2
import numpy as np
import time

def load_detector():
    """Load OpenCV's built-in frontal-face Haar cascade."""
    path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(path)
    if detector.empty():
        raise RuntimeError("無法載入 Haar Cascade 分類器")
    return detector

def detect_faces(image_bgr, scale_factor=1.1, min_neighbors=5, min_size=(40, 40)):
    detector = load_detector()
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    boxes = detector.detectMultiScale(
        gray, scaleFactor=scale_factor,
        minNeighbors=min_neighbors, minSize=min_size
    )
    return [tuple(map(int, box)) for box in boxes]

def anonymize_faces(image_bgr, boxes, pixel_size=12):
    """Replace each detected face region with a pixelated version."""
    output = image_bgr.copy()
    h, w = output.shape[:2]
    for x, y, bw, bh in boxes:
        x1, y1 = max(0, x), max(0, y)
        x2, y2 = min(w, x+bw), min(h, y+bh)
        roi = output[y1:y2, x1:x2]
        if roi.size == 0:
            continue
        small_w = max(1, roi.shape[1] // pixel_size)
        small_h = max(1, roi.shape[0] // pixel_size)
        tiny = cv2.resize(roi, (small_w, small_h), interpolation=cv2.INTER_AREA)
        output[y1:y2, x1:x2] = cv2.resize(
            tiny, (roi.shape[1], roi.shape[0]), interpolation=cv2.INTER_NEAREST
        )
    return output

def avatar_faces(image_bgr, boxes):
    """Cover detected face regions with a fictional, geometric avatar.
    This is a privacy-safe visual substitution, not identity transfer."""
    output = image_bgr.copy()
    h, w = output.shape[:2]
    for x, y, bw, bh in boxes:
        x1, y1 = max(0, x), max(0, y)
        x2, y2 = min(w, x+bw), min(h, y+bh)
        rw, rh = x2-x1, y2-y1
        if rw < 12 or rh < 12:
            continue
        # Solid background keeps the original facial identity unrecognizable.
        overlay = np.zeros((rh, rw, 3), dtype=np.uint8)
        overlay[:] = (190, 155, 105)  # muted teal-like BGR palette
        center = (rw//2, int(rh*0.48))
        radius = max(4, min(rw, rh)//3)
        cv2.circle(overlay, center, radius, (225, 205, 175), -1)
        eye_y = int(rh*0.43)
        eye_dx = max(3, rw//9)
        eye_r = max(1, rw//35)
        cv2.circle(overlay, (rw//2-eye_dx, eye_y), eye_r, (50, 50, 50), -1)
        cv2.circle(overlay, (rw//2+eye_dx, eye_y), eye_r, (50, 50, 50), -1)
        cv2.ellipse(overlay, (rw//2, int(rh*0.58)),
                    (max(3, rw//10), max(2, rh//18)), 0, 0, 180,
                    (80, 80, 80), max(1, rw//45))
        output[y1:y2, x1:x2] = overlay
        cv2.rectangle(output, (x1,y1), (x2,y2), (255,255,255), 2)
    return output

def run_demo(image_bgr):
    start = time.perf_counter()
    boxes = detect_faces(image_bgr)
    detect_seconds = time.perf_counter() - start
    avatar = avatar_faces(image_bgr, boxes)
    mosaic = anonymize_faces(image_bgr, boxes)
    return {
        "boxes": boxes,
        "avatar": avatar,
        "mosaic": mosaic,
        "face_count": len(boxes),
        "detection_seconds": detect_seconds
    }
