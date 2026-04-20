"""
detector.py — YOLOv8n vehicle detection
Detects: car, motorcycle, bus, truck from any image
"""

import numpy as np
from ultralytics import YOLO
import cv2

# COCO class IDs for vehicles
VEHICLE_CLASSES = {
    2:  "car",
    3:  "motorcycle",
    5:  "bus",
    7:  "truck"
}

class VehicleDetector:
    def __init__(self, model_path: str = "yolov8n.pt", confidence: float = 0.4):
        """
        Load YOLOv8 nano model.
        On first run it auto-downloads yolov8n.pt (~6MB).
        confidence: minimum detection threshold (0.0–1.0)
        """
        print(f"[Detector] Loading YOLOv8n model... (downloads on first run)")
        self.model = YOLO(model_path)
        self.confidence = confidence
        print(f"[Detector] Model ready. Confidence threshold: {confidence}")

    def detect(self, image_bytes: bytes) -> dict:
        """
        Run inference on raw image bytes.
        Returns dict with total count and per-class breakdown.
        """
        # Decode image bytes → numpy array (OpenCV)
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if img is None:
            return {"total_vehicles": 0, "breakdown": {}, "error": "Could not decode image"}

        # Run YOLO inference
        results = self.model(img, verbose=False)[0]

        breakdown = {
            "car": 0,
            "motorcycle": 0,
            "bus": 0,
            "truck": 0
        }

        for box in results.boxes:
            class_id = int(box.cls[0])
            conf = float(box.conf[0])

            if class_id in VEHICLE_CLASSES and conf >= self.confidence:
                label = VEHICLE_CLASSES[class_id]
                breakdown[label] += 1

        total = sum(breakdown.values())

        return {
            "total_vehicles": total,
            "breakdown": breakdown
        }
