"""
test_api.py — Local API tester
Usage:  python test_api.py path/to/your_image.jpg
"""

import sys
import json
import requests

API_URL = "http://127.0.0.1:5000/detect"

def test(image_path: str):
    print(f"\n📸 Sending image: {image_path}")
    print(f"   → POST {API_URL}\n")

    with open(image_path, "rb") as f:
        response = requests.post(API_URL, files={"image": f})

    data = response.json()
    print(json.dumps(data, indent=2))

    if data.get("success"):
        count = data["vehicle_count"]
        level = data["signal_recommendation"]["congestion_level"]
        green = data["signal_recommendation"]["green_duration_seconds"]
        ms    = data["inference_time_ms"]

        print(f"\n✅ Result:")
        print(f"   Vehicles detected : {count}")
        print(f"   Congestion level  : {level}")
        print(f"   Green light time  : {green}s")
        print(f"   Inference time    : {ms}ms")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_api.py <image_path>")
        print("Example: python test_api.py road.jpg")
        sys.exit(1)

    test(sys.argv[1])
