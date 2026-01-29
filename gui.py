import tkinter as tk
from tkinter import messagebox
import os, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))

def run_capture():
    subprocess.Popen([sys.executable, os.path.join(BASE, "capture_faces.py")])

def run_attendance():
    subprocess.Popen([sys.executable, os.path.join(BASE, "main.py")])

def open_excel():
    file = os.path.join(BASE, "attendance.xlsx")
    if os.path.exists(file):
        os.startfile(file)
    else:
        messagebox.showinfo("Info", "No attendance file found")

root = tk.Tk()
root.title("AI Attendance System")
root.geometry("400x300")

tk.Label(root, text="AI ATTENDANCE SYSTEM", font=("Arial",16,"bold")).pack(pady=20)

tk.Button(root, text="Register Student", width=25, height=2, command=run_capture).pack(pady=5)
tk.Button(root, text="Mark Attendance", width=25, height=2, command=run_attendance).pack(pady=5)
tk.Button(root, text="Open Excel Report", width=25, height=2, command=open_excel).pack(pady=5)
tk.Button(root, text="Exit", width=25, height=2, command=root.destroy).pack(pady=5)

root.mainloop()
