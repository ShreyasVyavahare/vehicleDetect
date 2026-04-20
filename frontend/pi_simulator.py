import cv2
import requests
import time
from traffic_display import dashboard

# Configuration
API_URL = "http://127.0.0.1:5000/detect"

def run_simulation():
    cap = cv2.VideoCapture(0) # 0 is your laptop webcam
    
    print("🚦 Simulator Started. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret: break

        # 1. Capture and Save Frame
        img_path = "live_traffic.jpg"
        cv2.imwrite(img_path, frame)
        cv2.imshow("Traffic Camera Feed", frame)

        # 2. Send to your Flask API
        try:
            with open(img_path, 'rb') as f:
                files = {'image': f}
                response = requests.post(API_URL, files=files)
                data = response.json()

            if data['success']:
                count = data['vehicle_count']
                green_time = data['signal_recommendation']['green_duration_seconds']
                
                print(f"Detected: {count} vehicles. Setting Green for {green_time}s")

                # 3. Simulate Signal Cycle
                dashboard.set_light("green", green_time)
                time.sleep(green_time)
                
                dashboard.set_light("yellow", 3)
                time.sleep(3)
                
                dashboard.set_light("red", 5)
                time.sleep(5)

        except Exception as e:
            print(f"Connection Error: {e}")
            time.sleep(2)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_simulation()