import tkinter as tk
from tkinter import filedialog
import os
from model import OTPClassifier
import pyttsx4

classifier = OTPClassifier()
classifier.load()
engine = pyttsx4.init()
engine.setProperty("rate", 160)

def alarm():
    engine.say("SCAM CALL DETECTED! HANG UP NOW!")
    engine.runAndWait()

def check_file():
    file = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])
    if file:
        status.config(text="Analyzing file...", fg="yellow")
        root.update()
        try:
            from audio_processor import transcribe_audio
            text = transcribe_audio(file).lower()
            result = classifier.predict(text)
            if result["is_scam"] or result["rule_score"] > 0.2:
                status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 36, "bold"))
                alarm()
            else:
                status.config(text="SAFE CALL", fg="#00ff00", font=("Arial", 36, "bold"))
        except:
            status.config(text="Error reading file", fg="orange")

root = tk.Tk()
root.title("OTP SCAM DETECTOR - FILE VERSION")
root.geometry("700x500")
root.configure(bg="black")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 34, "bold"), fg="#00ff00", bg="black").pack(pady=60)
tk.Label(root, text="Click button → Choose any .wav scam file → See result instantly", font=("Arial", 16), fg="white", bg="black").pack(pady=20)

status = tk.Label(root, text="Ready", font=("Arial", 24), fg="yellow", bg="black")
status.pack(pady=50)

tk.Button(root, text="SELECT SCAM AUDIO FILE", font=("Arial", 20, "bold"), bg="#00ff00", fg="black", height=3, width=30, command=check_file).pack(pady=40)
tk.Button(root, text="EXIT", font=("Arial", 14), bg="red", fg="white", command=root.quit).pack(pady=20)

root.mainloop()
