import tkinter as tk
from truck_details import open_truck_details
from style import *

USERS = {
    "admin": {"password": "admin123", "role": "admin"},
    "driver": {"password": "driver123", "role": "driver"}
}

def open_login():
    root = tk.Tk()
    root.title("Login")
    root.geometry("400x320")
    root.configure(bg=BG)

    tk.Label(root, text="Truck Monitoring System",
             bg=BG, fg=TEXT, font=FONT_TITLE).pack(pady=20)

    user = tk.Entry(root)
    user.pack(pady=5)

    pwd = tk.Entry(root, show="*")
    pwd.pack(pady=5)

    msg = tk.Label(root, bg=BG, fg="red")
    msg.pack()

    def login():
        u, p = user.get(), pwd.get()
        if u in USERS and USERS[u]["password"] == p:
            root.destroy()
            open_truck_details(USERS[u]["role"])
        else:
            msg.config(text="Invalid login")

    tk.Button(root, text="LOGIN", bg=BTN1, fg="white",
              font=FONT_BTN, width=20,
              command=login).pack(pady=20)

    root.mainloop()
