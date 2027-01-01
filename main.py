import tkinter as tk
import os
import sys

from database import create_tables
from customers import open_customers
from cylinders import open_cylinders
from refills import open_refills
from payments import open_payments
from reports import open_reports
from backup import open_backup


# Set Application Directory
if getattr(sys, "frozen", False):
    application_directory = os.path.dirname(sys.executable)
else:
    application_directory = os.path.dirname(os.path.abspath(__file__))

os.chdir(application_directory)


# Initialize Database
create_tables()


# Main Window
root = tk.Tk()
root.title("Household Gas Cylinder & Refill Diary")
root.geometry("1200x800")
root.state("zoomed")
root.configure(bg="#F2F5F9")


# Heading
heading = tk.Label(
    root,
    text="HOUSEHOLD GAS CYLINDER & REFILL DIARY",
    font=("Arial", 26, "bold"),
    bg="#F2F5F9",
    fg="#1E3A5F"
)
heading.pack(pady=35)


# Subtitle
subtitle = tk.Label(
    root,
    text="Manage Customers, Cylinders, Refills and Payments",
    font=("Arial", 14),
    bg="#F2F5F9",
    fg="#555555"
)
subtitle.pack(pady=8)


# Button Style
button_style = {
    "font": ("Arial", 14, "bold"),
    "width": 30,
    "height": 2,
    "bg": "#2563EB",
    "fg": "white",
    "activebackground": "#1D4ED8",
    "activeforeground": "white",
    "bd": 0,
    "cursor": "hand2"
}


# Dashboard Buttons
tk.Button(
    root,
    text="Customer Management",
    command=open_customers,
    **button_style
).pack(pady=7)

tk.Button(
    root,
    text="Cylinder Management",
    command=open_cylinders,
    **button_style
).pack(pady=7)

tk.Button(
    root,
    text="Refill Management",
    command=open_refills,
    **button_style
).pack(pady=7)

tk.Button(
    root,
    text="Payment Management",
    command=open_payments,
    **button_style
).pack(pady=7)

tk.Button(
    root,
    text="Daily Reports",
    command=open_reports,
    **button_style
).pack(pady=7)

tk.Button(
    root,
    text="Backup & Restore",
    command=open_backup,
    **button_style
).pack(pady=7)


# Exit Button
tk.Button(
    root,
    text="Exit Application",
    command=root.destroy,
    font=("Arial", 13, "bold"),
    width=20,
    height=2,
    bg="#DC2626",
    fg="white",
    cursor="hand2"
).pack(pady=18)


# Start Application
root.mainloop()