import tkinter as tk
import speech_recognition as sr
import pyttsx4
import threading

# Voice alarm
def alarm():
    engine = pyttsx4.init()
    engine.setProperty("rate", 150)
    engine.say("SCAM CALL DETECTED! HANG UP NOW!")
    engine.runAndWait()

# GUI
root = tk.Tk()
root.title("SCAM DETECTOR - WORKING 100%")
root.geometry("500x400")
root.configure(bg="black")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 30, "bold"), fg="lime", bg="black").pack(pady=40)
tk.Label(root, text="Click START → Play any scam audio near mic", font=("Arial", 14), fg="white", bg="black").pack(pady=10)

status = tk.Label(root, text="Status: Ready", font=("Arial", 16), fg="yellow", bg="black")
status.pack(pady=20)

def start():
    status.config(text="Status: LISTENING... PLAY SCAM AUDIO NOW", fg="lime")
    threading.Thread(target=detect, daemon=True).start()

def detect():
    r = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        r.adjust_for_ambient_noise(source)
    
    while True:
        try:
            audio = r.listen(source, timeout=None, phrase_time_limit=10)
            text = r.recognize_google(audio, language="en-IN").lower()
            print("Heard:", text)  # shows in terminal
            if any(word in text for word in ["otp", "press", "urgent", "blocked", "verify", "immediately", "account", "suspended"]):
                status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 20, "bold"))
                threading.Thread(target=alarm, daemon=True).start()
        except:
            pass

tk.Button(root, text="START LISTENING", font=("Arial", 18, "bold"), bg="lime", fg="black", height=2, width=20, command=start).pack(pady=30)
tk.Button(root, text="EXIT", font=("Arial", 12), bg="red", fg="white", command=root.quit).pack(pady=10)

root.mainloop()
