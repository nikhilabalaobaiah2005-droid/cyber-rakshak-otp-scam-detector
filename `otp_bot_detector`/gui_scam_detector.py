import tkinter as tk
import speech_recognition as sr
import pyttsx4
import threading
import os
from model import OTPClassifier

classifier = OTPClassifier()
classifier.load()
engine = pyttsx4.init()
engine.setProperty("rate", 160)

def speak(): engine.say("SCAM CALL DETECTED! HANG UP NOW!"); engine.runAndWait()

root = tk.Tk()
root.title("OTP SCAM SHIELD")
root.geometry("600x500")
root.configure(bg="#000000")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 28, "bold"), fg="#00ff00", bg="#000000").pack(pady=40)
canvas = tk.Canvas(root, width=220, height=220, bg="#000000", highlightthickness=0)
canvas.pack(pady=20)
circle = canvas.create_oval(10,10,210,210, fill="#333333", outline="#00ff00", width=8)
status = tk.Label(root, text="Click START – then play any scam audio", font=("Arial", 16), fg="white", bg="#000000")
status.pack(pady=10)

def start():
    canvas.itemconfig(circle, fill="#00ff00")
    status.config(text="LIVE – PLAY SCAM AUDIO NOW")
    threading.Thread(target=listen, daemon=True).start()

def listen():
    r = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source: r.adjust_for_ambient_noise(source, duration=1)
    while True:
        try:
            audio = r.listen(source, phrase_time_limit=6)
            try:
                text = r.recognize_google(audio).lower()   # ← NOW USING GOOGLE (super accurate)
                if any(w in text for w in ["otp","press","urgent","suspended","blocked","verify","immediately"]):
                    result = classifier.predict(text)
                    if result["is_scam"] or result["rule_score"] > 0.2:   # ← lowered threshold
                        canvas.itemconfig(circle, fill="#ff0000")
                        status.config(text="SCAM DETECTED – HANG UP!")
                        threading.Thread(target=speak, daemon=True).start()
            except: pass
        except: pass

tk.Button(root, text="START LIVE PROTECTION", font=("Arial", 18, "bold"), bg="#00ff00", fg="black", height=2, width=30, command=start).pack(pady=30)
tk.Button(root, text="EXIT", font=("Arial", 14), bg="#ff4444", fg="white", command=root.quit).pack(pady=10)
root.mainloop()
