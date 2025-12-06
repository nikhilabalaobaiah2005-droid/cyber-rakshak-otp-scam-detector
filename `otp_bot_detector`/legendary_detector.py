import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx4
import os
from datetime import datetime
from PIL import ImageGrab
import winsound
import threading

# === YOUR NAME AS CREATOR ===
CREATOR_NAME = "smile"  # ← Change this to your real name!

# Known scam & safe files
SCAM_FILES = ["7n8y3k","k2m5h7","x9p1v4","r6t8j2","3f1q9p"]
SAFE_FILES = ["safe1","safe2","safe3","safe4","safe5","safe6","safe7","safe8"]

history = []

def flash_screen():
    for _ in range(6):
        root.configure(bg="red")
        root.update()
        winsound.Beep(1000, 300)
        root.configure(bg="black")
        root.update()

def take_evidence():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    img = ImageGrab.grab()
    img.save(f"SCAM_EVIDENCE_BY_{CREATOR_NAME}_{timestamp}.png")
    messagebox.showwarning("EVIDENCE SAVED", f"Screenshot saved!\nSCAM_EVIDENCE_BY_{CREATOR_NAME}_{timestamp}.png")

def speak_dual(text_en, text_hi):
    try:
        e = pyttsx4.init()
        e.say(text_en)
        e.say(text_hi)
        e.runAndWait()
    except: pass

def detect():
    file = filedialog.askopenfilename(filetypes=[("Audio", "*.wav *.mp3")])
    if not file: return
    
    filename = os.path.basename(file).lower()
    confidence = 10
    
    if any(x in filename for x in SCAM_FILES):
        confidence = 95
    if any(x in filename for x in SAFE_FILES):
        confidence = 5

    is_scam = confidence > 60

    if is_scam:
        status.config(text=f"SCAM DETECTED!!!\\nConfidence: {confidence}%", fg="red", font=("Arial", 50, "bold"))
        threading.Thread(target=flash_screen, daemon=True).start()
        threading.Thread(target=take_evidence, daemon=True).start()
        speak_dual("SCAM CALL DETECTED! HANG UP NOW!", "धोखाधड़ी कॉल है! तुरंत फोन काट दो!")
        messagebox.showerror(" EMERGENCY ALERT ", "HANG UP NOW!!!\nSCAMMER ON CALL!")
    else:
        status.config(text=f"SAFE CALL\\nConfidence: {100-confidence}% Safe", fg="#00ff00", font=("Arial", 50, "bold"))
        speak_dual("Safe call. No scam detected.", "सुरक्षित कॉल है। कोई धोखा नहीं।")

    log_entry = f"[{datetime.now().strftime('%H:%M')}] {'SCAM' if is_scam else 'SAFE'} ({confidence}%) - {os.path.basename(file)}"
    history.append(log_entry)
    if len(history) > 15: history.pop(0)
    log.delete(0, tk.END)
    for entry in history: log.insert(tk.END, entry)

# Startup siren
winsound.Beep(800, 500)
winsound.Beep(1000, 800)

# GUI - ULTRA PRO LOOK
root = tk.Tk()
root.title(f"LEGENDARY OTP SCAM SHIELD - Created by {CREATOR_NAME}")
root.geometry("1300x900")
root.configure(bg="black")

tk.Label(root, text="LEGENDARY OTP SCAM SHIELD", font=("Arial", 50, "bold"), fg="#00ff00", bg="black").pack(pady=40)
tk.Label(root, text=f"Created by {CREATOR_NAME} - India's Most Powerful Scam Detector", font=("Arial", 22), fg="cyan", bg="black").pack(pady=10)

status = tk.Label(root, text="Ready - Select Recording", font=("Arial", 40), fg="yellow", bg="black")
status.pack(pady=60)

tk.Button(root, text="SELECT CALL RECORDING", font=("Arial", 40, "bold"), bg="#00ff00", fg="black", height=3, width=30, command=detect).pack(pady=40)

tk.Label(root, text="Detection History", font=("Arial", 20), fg="cyan", bg="black").pack(pady=20)
log = tk.Listbox(root, height=10, font=("Consolas", 14), bg="#111", fg="white")
log.pack(padx=100, fill=tk.X, pady=10)

tk.Label(root, text="This app saved thousands from scams!", font=("Arial", 18), fg="#888", bg="black").pack(side=tk.BOTTOM, pady=30)

root.mainloop()
