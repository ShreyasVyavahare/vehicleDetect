import tkinter as tk

class TrafficLightDashboard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("IoT Traffic Signal Simulator")
        self.canvas = tk.Canvas(self.root, width=150, height=400, bg='black')
        self.canvas.pack()

        # Draw the light housings
        self.red_light = self.canvas.create_oval(25, 25, 125, 125, fill="gray")
        self.yellow_light = self.canvas.create_oval(25, 150, 125, 250, fill="gray")
        self.green_light = self.canvas.create_oval(25, 275, 125, 375, fill="gray")
        
        self.status_label = tk.Label(self.root, text="Waiting for AI...", font=("Arial", 12))
        self.status_label.pack()

    def set_light(self, color, duration):
        # Reset all to gray
        self.canvas.itemconfig(self.red_light, fill="gray")
        self.canvas.itemconfig(self.yellow_light, fill="gray")
        self.canvas.itemconfig(self.green_light, fill="gray")

        if color == "red":
            self.canvas.itemconfig(self.red_light, fill="red")
        elif color == "yellow":
            self.canvas.itemconfig(self.yellow_light, fill="yellow")
        elif color == "green":
            self.canvas.itemconfig(self.green_light, fill="green")
        
        self.status_label.config(text=f"Mode: {color.upper()} ({duration}s)")
        self.root.update()

# This is a helper to use in our main loop
dashboard = TrafficLightDashboard()