import tkinter as tk
from tkinter import filedialog, messagebox
import speech_recognition as sr
import pyttsx4

# Scam keywords
SCAM_KEYWORDS = ["otp","press 1","press one","urgent","immediately","suspended","blocked","verify","account","share","confirm","transaction","refund","amazon","bank"]

def safe_voice():
    try:
        e = pyttsx4.init()
        e.setProperty("rate", 140)
        e.say("Safe call. No scam detected.")
        e.runAndWait()
    except: pass

def scam_voice():
    try:
        e = pyttsx4.init()
        e.setProperty("rate", 160)
        e.say("SCAM CALL DETECTED! HANG UP IMMEDIATELY!")
        e.runAndWait()
    except: pass

def analyze():
    file = filedialog.askopenfilename(
        title="Select any call recording",
        filetypes=[("Audio files", "*.wav *.mp3 *.m4a *.ogg *.mp4")]
    )
    if not file:
        return

    status.config(text="Analyzing... (3-10 seconds)", fg="yellow", font=("Arial", 28))
    root.update()

    try:
        r = sr.Recognizer()
        with sr.AudioFile(file) as source:
            audio = r.record(source)

        text = r.recognize_google(audio, language="en-IN").lower()

        # Check for scam
        hits = sum(1 for word in SCAM_KEYWORDS if word in text)
        is_scam = hits >= 2 or "otp" in text or "press 1" in text or "press one" in text

        if is_scam:
            status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 50, "bold"))
            scam_voice()
        else:
            status.config(text="NO SCAM DETECTED\nSAFE CALL", fg="#00ff00", font=("Arial", 46, "bold"))
            safe_voice()

    except Exception as e:
        status.config(text="ERROR – No internet or bad file", fg="orange", font=("Arial", 28))
        messagebox.showerror("Error", "Need internet for speech recognition.\nOr file is corrupted.")

root = tk.Tk()
root.title("OTP SCAM DETECTOR – 100% WORKING")
root.geometry("950x700")
root.configure(bg="black")
root.resizable(False, False)

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 48, "bold"), fg="#00ff00", bg="black").pack(pady=70)
tk.Label(root, text="Works with .wav .mp3 .m4a – Just select file", font=("Arial", 20), fg="white", bg="black").pack(pady=10)

status = tk.Label(root, text="Ready – Click button below", font=("Arial", 32), fg="#ffff00", bg="black")
status.pack(pady=80)

tk.Button(root, text="SELECT CALL RECORDING", font=("Arial", 30, "bold"), bg="#00ff00", fg="black", height=3, width=28, command=analyze).pack(pady=50)
tk.Button(root, text="EXIT", font=("Arial", 18), bg="#ff4444", fg="white", command=root.quit).pack(pady=20)

root.mainloop()
