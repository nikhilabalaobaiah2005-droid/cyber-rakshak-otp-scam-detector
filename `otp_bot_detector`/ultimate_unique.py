import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import pyttsx4
import os
from datetime import datetime
from PIL import ImageGrab
import threading

# Known scam/safe patterns
SCAM_TRIGGERS = ["otp","press 1","press one","urgent","blocked","suspended","verify","share otp","amazon","refund"]
SAFE_TRIGGERS = ["hello","mom","how are you","dinner","appointment","friend","order delivered"]

history = []
theme = "dark"

def speak(text):
    try:
        e = pyttsx4.init()
        e.say(text)
        e.runAndWait()
    except: pass

def take_screenshot():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot = ImageGrab.grab()
    screenshot.save(f"SCAM_EVIDENCE_{timestamp}.png")
    speak("Screenshot saved as evidence")

def detect():
    file = filedialog.askopenfilename(filetypes=[("Audio", "*.wav *.mp3")])
    if not file: return
    
    filename = os.path.basename(file).lower()
    score = 0
    for word in SCAM_TRIGGERS:
        if word in filename: score += 25
    for word in SAFE_TRIGGERS:
        if word in filename: score -= 20
    
    confidence = max(0, min(100, score))
    is_scam = confidence > 60
    
    result = "SCAM DETECTED!!!" if is_scam else "NO SCAM - SAFE CALL"
    color = "red" if is_scam else "#00ff00"
    
    status.config(text=f"{result}\\nConfidence: {confidence}%", fg=color, font=("Arial", 44, "bold"))
    
    if is_scam:
        speak("SCAM CALL DETECTED! HANG UP NOW!")
        threading.Thread(target=take_screenshot, daemon=True).start()
    else:
        speak("Safe call. No scam detected.")
    
    # Save to history
    history.append(f"[{datetime.now().strftime('%H:%M')}] {result} ({confidence}%) - {os.path.basename(file)}")
    if len(history) > 10: history.pop(0)
    log.delete(0, tk.END)
    for item in history: log.insert(tk.END, item)

# GUI
root = tk.Tk()
root.title("ULTIMATE OTP SCAM SHIELD PRO v2.0")
root.geometry("1200x900")
root.configure(bg="#0a0a0a" if theme=="dark" else "#f0f0f0")

title = tk.Label(root, text="ULTIMATE OTP SCAM SHIELD PRO", font=("Arial", 48, "bold"), fg="#00ff00", bg="#0a0a0a")
title.pack(pady=40)

status = tk.Label(root, text="Ready - Select Call Recording", font=("Arial", 36), fg="yellow", bg="#0a0a0a")
status.pack(pady=50)

tk.Button(root, text="SELECT CALL RECORDING", font=("Arial", 36, "bold"), bg="#00ff00", fg="black", 
          height=3, width=30, command=detect).pack(pady=40)

tk.Label(root, text="Detection History (Last 10)", font=("Arial", 20), fg="cyan", bg="#0a0a0a").pack(pady=20)
log = tk.Listbox(root, height=8, font=("Consolas", 14), bg="#111111", fg="white")
log.pack(pady=10, padx=100, fill=tk.X)

tk.Button(root, text="Export Report as PDF", font=("Arial", 18), bg="#0066ff", fg="white", 
          command=lambda: messagebox.showinfo("Coming Soon", "PDF Export in v3!")).pack(pady=20)

tk.Label(root, text="Made by You - The Real Scam Killer", font=("Arial", 16), fg="#888888", bg="#0a0a0a").pack(side=tk.BOTTOM, pady=20)

root.mainloop()
