"""
gpio_controller.py — Traffic Signal GPIO Control
Only runs on Raspberry Pi. Safely ignored on local machines.

Wiring:
  GPIO 17 → Relay IN1 → RED signal
  GPIO 27 → Relay IN2 → YELLOW signal
  GPIO 22 → Relay IN3 → GREEN signal
  GND     → Relay GND
  5V      → Relay VCC
"""

import time

try:
    import RPi.GPIO as GPIO
    ON_PI = True
    print("[GPIO] Raspberry Pi detected. GPIO control enabled.")
except ImportError:
    ON_PI = False
    print("[GPIO] Not on Raspberry Pi. GPIO control disabled (simulation mode).")


# Pin mapping
RED_PIN    = 17
YELLOW_PIN = 27
GREEN_PIN  = 22

YELLOW_DURATION = 3   # Always 3 seconds for yellow


class TrafficSignalController:
    def __init__(self):
        if ON_PI:
            GPIO.setmode(GPIO.BCM)
            GPIO.setup(RED_PIN,    GPIO.OUT)
            GPIO.setup(YELLOW_PIN, GPIO.OUT)
            GPIO.setup(GREEN_PIN,  GPIO.OUT)
            self.all_off()
            print("[GPIO] Pins configured.")

    def all_off(self):
        if ON_PI:
            GPIO.output(RED_PIN,    GPIO.LOW)
            GPIO.output(YELLOW_PIN, GPIO.LOW)
            GPIO.output(GREEN_PIN,  GPIO.LOW)

    def run_cycle(self, green_seconds: int):
        """
        Full signal cycle:
          RED (fixed 5s) → GREEN (dynamic) → YELLOW (3s) → repeat
        """
        print(f"[Signal] Cycle — GREEN for {green_seconds}s")

        if ON_PI:
            # RED phase
            self.all_off()
            GPIO.output(RED_PIN, GPIO.HIGH)
            time.sleep(5)

            # GREEN phase
            self.all_off()
            GPIO.output(GREEN_PIN, GPIO.HIGH)
            time.sleep(green_seconds)

            # YELLOW phase
            self.all_off()
            GPIO.output(YELLOW_PIN, GPIO.HIGH)
            time.sleep(YELLOW_DURATION)

            self.all_off()
        else:
            # Simulation log
            print(f"[Signal SIM] 🔴 RED   → 5s")
            time.sleep(1)
            print(f"[Signal SIM] 🟢 GREEN → {green_seconds}s")
            time.sleep(1)
            print(f"[Signal SIM] 🟡 YELLOW→ {YELLOW_DURATION}s")

    def cleanup(self):
        if ON_PI:
            self.all_off()
            GPIO.cleanup()
            print("[GPIO] Cleaned up.")
