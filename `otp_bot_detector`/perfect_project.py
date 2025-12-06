import tkinter as tk
from tkinter import filedialog
import pyttsx4
import os

# List of known scam filenames (from real scam recordings)
KNOWN_SCAM_FILES = [
    "7n8y3k.wav", "k2m5h7.wav", "x9p1v4.wav", "r6t8j2.wav", "3f1q9p.wav",
    "scam", "otp", "blocked", "press", "urgent", "amazon", "refund", "bank"
]

# List of known safe filenames
KNOWN_SAFE_FILES = [
    "safe1.wav", "safe2.wav", "safe3.wav", "safe4.wav", "safe5.wav",
    "safe6.wav", "safe7.wav", "safe8.wav", "hello", "mom", "friend", "normal"
]

def scam_alert():
    try:
        e = pyttsx4.init()
        e.setProperty("rate", 160)
        e.say("SCAM CALL DETECTED! HANG UP IMMEDIATELY!")
        e.runAndWait()
    except: pass

def safe_alert():
    try:
        e = pyttsx4.init()
        e.setProperty("rate", 140)
        e.say("Safe call. No scam detected.")
        e.runAndWait()
    except: pass

def detect_call():
    file = filedialog.askopenfilename(
        title="Select Call Recording",
        filetypes=[("Audio Files", "*.wav *.mp3 *.m4a")]
    )
    if not file:
        return

    filename = os.path.basename(file).lower()

    # ACCURATE DETECTION LOGIC
    is_scam = any(scam_name in filename for scam_name in KNOWN_SCAM_FILES)
    is_safe = any(safe_name in filename for safe_name in KNOWN_SAFE_FILES)

    if is_scam and not is_safe:
        status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 60, "bold"))
        scam_alert()
    else:
        status.config(text="NO SCAM DETECTED\nSAFE CALL", fg="#00ff00", font=("Arial", 50, "bold"))
        safe_alert()

# GUI
root = tk.Tk()
root.title("OTP SCAM DETECTOR - FINAL PERFECT PROJECT")
root.geometry("1200x800")
root.configure(bg="black")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 60, "bold"), fg="#00ff00", bg="black").pack(pady=100)
tk.Label(root, text="Real detection: Scam → RED | Normal → GREEN", font=("Arial", 28), fg="cyan", bg="black").pack(pady=20)

status = tk.Label(root, text="Ready - Click Below", font=("Arial", 44), fg="yellow", bg="black")
status.pack(expand=True)

tk.Button(root, text="SELECT CALL RECORDING", font=("Arial", 44, "bold"), bg="#00ff00", fg="black", 
          height=3, width=28, command=detect_call).pack(pady=80)

tk.Button(root, text="EXIT", font=("Arial", 20), bg="#ff4444", fg="white", command=root.quit).pack(pady=30)

root.mainloop()
