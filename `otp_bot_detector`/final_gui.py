import tkinter as tk
import speech_recognition as sr
import pyttsx4
import threading

def alarm():
    e = pyttsx4.init()
    e.setProperty("rate", 160)
    e.say("SCAM CALL DETECTED! HANG UP IMMEDIATELY!")
    e.runAndWait()

root = tk.Tk()
root.title("OTP SCAM DETECTOR")
root.geometry("650x500")
root.configure(bg="black")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 34, "bold"), fg="#00ff00", bg="black").pack(pady=50)
tk.Label(root, text="1. Click START\n2. Play scam audio LOUD near laptop mic", font=("Arial", 16), fg="white", bg="black").pack(pady=20)

status = tk.Label(root, text="Status: Ready", font=("Arial", 20), fg="yellow", bg="black")
status.pack(pady=40)

def start():
    status.config(text="LISTENING... PLAY AUDIO NOW", fg="#00ff00", font=("Arial", 24, "bold"))
    threading.Thread(target=detect, daemon=True).start()

def detect():
    try:
        r = sr.Recognizer()
        mic = sr.Microphone()
        with mic as source:
            r.adjust_for_ambient_noise(source, duration=1)
        status.config(text="Listening... Speak now!")
        
        audio = r.listen(source, timeout=20, phrase_time_limit=15)
        status.config(text="Recognizing...")
        text = r.recognize_google(audio, language="en-IN").lower()
        
        if any(k in text for k in ["otp","press","urgent","blocked","verify","account","suspended","immediately","one","share"]):
            status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 36, "bold"))
            threading.Thread(target=alarm, daemon=True).start()
        else:
            status.config(text="Safe call", fg="#00ff00")
    except sr.WaitTimeoutError:
        status.config(text="No audio detected", fg="orange")
    except:
        status.config(text="Could not hear - PLAY LOUDER", fg="orange")

tk.Button(root, text="START", font=("Arial", 22, "bold"), bg="#00ff00", fg="black", height=2, width=15, command=start).pack(pady=40)
root.mainloop()
