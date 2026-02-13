import tkinter as tk
from tkintermapview import TkinterMapView
from map_tracker import start_tracking
from style import *

def open_dashboard(route, speed, fuel):
    root = tk.Tk()
    root.title("Live Tracker")
    root.geometry("1100x650")
    root.configure(bg=BG)

    tk.Label(root, text="🚚 Live Truck Tracking",
             bg=BG, fg=TEXT, font=FONT_TITLE).pack(pady=10)

    info = tk.Label(root,
        text=f"Speed: {speed} km/h | Fuel: {fuel}% | ETA: calculating...",
        bg=BG, fg="cyan", font=FONT_LABEL)
    info.pack()

    map_widget = TkinterMapView(root, width=1000, height=480)
    map_widget.pack(pady=10)

    start_tracking(map_widget, route, info)

    root.mainloop()
