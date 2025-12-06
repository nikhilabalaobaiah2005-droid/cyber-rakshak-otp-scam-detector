import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx4
from audio_processor import transcribe_audio
from model import OTPClassifier

classifier = OTPClassifier()
classifier.load()

def alarm():
    e = pyttsx4.init()
    e.setProperty("rate", 160)
    e.say("SCAM CALL DETECTED! HANG UP IMMEDIATELY!")
    e.runAndWait()

def check():
    file = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])
    if not file:
        return
    if not file.lower().endswith(".wav"):
        messagebox.showerror("Error", "Please select a .WAV file only!")
        return
        
    status.config(text="Analyzing...", fg="yellow")
    root.update()
    
    text = transcribe_audio(file)
    result = classifier.predict(text)
    
    if result["is_scam"] or result["rule_score"] > 0.15:
        status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 40, "bold"))
        alarm()
    else:
        status.config(text="SAFE CALL", fg="#00ff00", font=("Arial", 40, "bold"))

root = tk.Tk()
root.title("OTP SCAM DETECTOR - FINAL WORKING")
root.geometry("800x600")
root.configure(bg="black")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 40, "bold"), fg="#00ff00", bg="black").pack(pady=80)
tk.Label(root, text="Select any .WAV scam file → Instant result", font=("Arial", 16), fg="white", bg="black").pack(pady=20)

status = tk.Label(root, text="Ready", font=("Arial", 30), fg="yellow", bg="black")
status.pack(pady=60)

tk.Button(root, text="SELECT .WAV FILE", font=("Arial", 24, "bold"), bg="#00ff00", fg="black", height=3, width=30, command=check).pack(pady=40)
tk.Button(root, text="EXIT", font=("Arial", 16), bg="red", fg="white", command=root.quit).pack(pady=20)

root.mainloop()
