"""
Traffic Signal AI — Flask API
POST /detect  →  JSON vehicle count + breakdown
"""

from flask import Flask, request, jsonify
from detector import VehicleDetector
import time
import os

app = Flask(__name__)
detector = VehicleDetector()

@app.route("/", methods=["GET"])
def health():
    return jsonify({
        "status": "online",
        "service": "Traffic Vehicle Counter API",
        "version": "1.0.0",
        "endpoints": {
            "POST /detect": "Upload image → get vehicle count"
        }
    })

@app.route("/detect", methods=["POST"])
def detect():
    # ── Validate request ──────────────────────────────────────────
    if "image" not in request.files:
        return jsonify({
            "success": False,
            "error": "No image file provided. Send as form-data with key 'image'."
        }), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"success": False, "error": "Empty filename"}), 400

    allowed = {"jpg", "jpeg", "png", "bmp", "webp"}
    ext = file.filename.rsplit(".", 1)[-1].lower()
    if ext not in allowed:
        return jsonify({"success": False, "error": f"Unsupported format '{ext}'. Use: {allowed}"}), 400

    # ── Run inference ─────────────────────────────────────────────
    start = time.time()
    image_bytes = file.read()
    result = detector.detect(image_bytes)
    elapsed = round((time.time() - start) * 1000, 1)   # ms

    # ── Build response ────────────────────────────────────────────
    count = result["total_vehicles"]

    # Dynamic signal timing logic (also used by GPIO controller on Pi)
    green_duration = compute_green_time(count)

    response = {
        "success": True,
        "vehicle_count": count,
        "breakdown": result["breakdown"],
        "signal_recommendation": {
            "green_duration_seconds": green_duration,
            "congestion_level": congestion_label(count)
        },
        "inference_time_ms": elapsed,
        "image_info": {
            "filename": file.filename,
            "size_bytes": len(image_bytes)
        }
    }

    return jsonify(response), 200


def compute_green_time(count: int) -> int:
    """Scale green light duration based on vehicle count."""
    if count == 0:
        return 10           # Minimum green — no vehicles
    elif count <= 5:
        return 15
    elif count <= 15:
        return 30
    elif count <= 30:
        return 45
    else:
        return 60           # Maximum green


def congestion_label(count: int) -> str:
    if count == 0:    return "CLEAR"
    elif count <= 5:  return "LOW"
    elif count <= 15: return "MODERATE"
    elif count <= 30: return "HIGH"
    else:             return "CRITICAL"


if __name__ == "__main__":
    print("\n🚦 Traffic AI API starting...")
    print("   Local URL : http://127.0.0.1:5000")
    print("   POST /detect  with form-data key 'image'\n")
    app.run(host="0.0.0.0", port=5000, debug=True)
