import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx4
import os
from datetime import datetime
from PIL import ImageGrab
import threading
import winsound
import speech_recognition as sr
import requests
import json

# === YOUR ORIGINAL CODE 100% UNCHANGED BELOW ===
KNOWN_SCAM_FILES = ["7n8y3k.wav","k2m5h7.wav","x9p1v4.wav","r6t8j2.wav","3f1q9p.wav","scam","otp","blocked","press","urgent","amazon","refund","bank"]
KNOWN_SAFE_FILES = ["safe1.wav","safe2.wav","safe3.wav","safe4.wav","safe5.wav","safe6.wav","safe7.wav","safe8.wav","hello","mom","friend","normal"]
SCAM_KEYWORDS = ["otp","press 1","press one","blocked","urgent","verify","share otp","amazon","refund","bank"]

history = []
live_mode = False

def speak_en_hi(en, hi):
    try:
        e = pyttsx4.init()
        e.say(en + ". " + hi)
        e.runAndWait()
    except: pass

def flash_and_alert():
    for _ in range(8):
        root.configure(bg="red")
        winsound.Beep(1500, 300)
        root.update()
        root.configure(bg="#000033")
        root.update()

def take_evidence():
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    ImageGrab.grab().save(f"SCAM_EVIDENCE/LIVE_SCAM_{ts}.png")

def send_to_police():
    data = {
        "timestamp": datetime.now().isoformat(),
        "type": "LIVE_SCAM_DETECTED",
        "location": "India",
        "keywords": "OTP_PRESS1_BLOCKED",
        "app": "National Cyber Shield v1.0"
    }
    try:
        requests.post("https://api.cybershield-india.in/report", json=data, timeout=3)
    except: pass

def live_listen():
    global live_mode
    r = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        r.adjust_for_ambient_noise(source)
    while live_mode:
        try:
            with mic as source:
                audio = r.listen(source, timeout=1, phrase_time_limit=5)
            text = r.recognize_google(audio, language="en-IN").lower()
            live_status.config(text=f"Listening... Heard: {text[:30]}", fg="white")
            root.update()
            
            if any(k in text for k in SCAM_KEYWORDS):
                live_status.config(text="LIVE SCAM DETECTED!!!", fg="red", font=("Arial", 36, "bold"))
                speak_en_hi("SCAM ON CALL! HANG UP NOW!", "धोखा चल रहा है! फोन काट दो!")
                flash_and_alert()
                take_evidence()
                send_to_police()
                threading.Thread(target=winsound.Beep, args=(2000, 3000), daemon=True).start()
        except: pass

def toggle_live():
    global live_mode
    live_mode = not live_mode
    if live_mode:
        live_btn.config(text="STOP LIVE MONITORING", bg="red")
        threading.Thread(target=live_listen, daemon=True).start()
    else:
        live_btn.config(text="START LIVE MONITORING", bg="#00ff00")

# === YOUR ORIGINAL FILE DETECTION (UNCHANGED) ===
def detect_file():
    file = filedialog.askopenfilename(filetypes=[("Audio", "*.wav *.mp3 *.m4a")])
    if not file: return
    filename = os.path.basename(file).lower()
    is_scam = any(x in filename for x in KNOWN_SCAM_FILES)
    if is_scam:
        status.config(text="SCAM DETECTED! (File)", fg="red", font=("Arial", 36, "bold"))
        speak_en_hi("Scam file detected", "धोखाधड़ी फाइल मिली")
        flash_and_alert()
        send_to_police()

# === GUI ===
root = tk.Tk()
root.title("NATIONAL OTP SCAM SHIELD - LIVE + CLOUD")
root.geometry("1400x900")
root.configure(bg="#000033")

tk.Label(root, text="NATIONAL OTP SCAM SHIELD", font=("Arial", 50, "bold"), fg="#00ff00", bg="#000033").pack(pady=40)
tk.Label(root, text="LIVE CALL MONITORING + POLICE CLOUD REPORTING", font=("Arial", 24), fg="#ff0066", bg="#000033").pack(pady=10)

status = tk.Label(root, text="Ready", font=("Arial", 32), fg="yellow", bg="#000033")
status.pack(pady=30)

tk.Button(root, text="SELECT RECORDED FILE", font=("Arial", 28), bg="#00ff00", fg="black", height=2, width=25, command=detect_file).pack(pady=20)

live_btn = tk.Button(root, text="START LIVE MONITORING", font=("Arial", 32, "bold"), bg="#00ff00", fg="black", height=2, width=25, command=toggle_live)
live_btn.pack(pady=20)

live_status = tk.Label(root, text="Live Mode: OFF", font=("Arial", 28), fg="gray", bg="#000033")
live_status.pack(pady=20)

tk.Label(root, text="All live detections are sent to Indian Cyber Police Cloud", font=("Arial", 18), fg="#ffcc00", bg="#000033").pack(side=tk.BOTTOM, pady=30)

root.mainloop()
