import tkinter as tk
import random
from style import *
from dashboard import open_dashboard

def open_truck_details(role):
    root = tk.Tk()
    root.title("Truck Details")
    root.geometry("520x600")
    root.configure(bg=BG)

    tk.Label(root, text="Truck Details",
             bg=BG, fg=TEXT, font=FONT_TITLE).pack(pady=10)

    form = tk.Frame(root, bg=CARD)
    form.pack(padx=20, pady=10, fill="x")

    # Auto Truck ID
    truck_id = f"TRK-{random.randint(100,999)}"

    def label(text):
        tk.Label(form, text=text, bg=CARD, fg=TEXT,
                 font=FONT_LABEL).pack(anchor="w", padx=10)

    label("Truck ID")
    tk.Label(form, text=truck_id, bg=CARD, fg="cyan").pack(anchor="w", padx=10)

    label("Driver Name")
    driver = tk.StringVar(value="Ramesh Kumar")
    tk.OptionMenu(form, driver, "Ramesh Kumar", "Suresh", "Anil").pack(fill="x", padx=10)

    label("Route")
    route = tk.StringVar(value="Karnataka → Tamil Nadu")
    tk.OptionMenu(form, route,
                  "Karnataka → Tamil Nadu",
                  "Maharashtra → Gujarat").pack(fill="x", padx=10)

    label("Current City")
    city = tk.StringVar(value="Hosur")
    tk.OptionMenu(form, city, "Bangalore", "Hosur", "Salem").pack(fill="x", padx=10)

    label("Speed (km/h)")
    speed = tk.IntVar(value=65)
    tk.Entry(form, textvariable=speed).pack(fill="x", padx=10)

    label("Fuel (%)")
    fuel = tk.IntVar(value=70)
    tk.Entry(form, textvariable=fuel).pack(fill="x", padx=10)

    label("Load Weight (kg)")
    load = tk.IntVar(value=7200)
    tk.Entry(form, textvariable=load).pack(fill="x", padx=10)

    label("Status")
    status = tk.StringVar(value="Running")
    tk.OptionMenu(form, status,
                  "Running", "Idle", "Stopped", "Maintenance").pack(fill="x", padx=10)

    alert = tk.Label(root, bg=BG, fg="orange")
    alert.pack()

    def start_tracker():
        if speed.get() > 80:
            alert.config(text="⚠ Over-Speed Alert!")
        root.destroy()
        open_dashboard(route.get(), speed.get(), fuel.get())

    tk.Button(root, text="START LIVE TRACKER",
              bg=BTN2, fg="white", font=FONT_BTN,
              width=25,
              command=start_tracker).pack(pady=20)

    root.mainloop()
