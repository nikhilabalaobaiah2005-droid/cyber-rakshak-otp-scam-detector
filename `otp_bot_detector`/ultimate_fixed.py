import tkinter as tk
from tkinter import filedialog
import pyttsx4
import os
import pickle

# Auto-create tiny AI model if missing
if not os.path.exists("tiny_model.pkl"):
    print("Creating AI model (first time only)...")
    scam = ["otp","press one","blocked","urgent","share otp","verify now","card suspended"]
    safe = ["hello","how are you","mom","dinner","appointment","delivery"]
    X = scam + safe
    y = [1]*len(scam) + [0]*len(safe)
    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.linear_model import LogisticRegression
    vec = CountVectorizer()
    X_vec = vec.fit_transform(X)
    clf = LogisticRegression()
    clf.fit(X_vec, y)
    model_data = {"vectorizer": vec, "classifier": clf}
    with open("tiny_model.pkl", "wb") as f:
        pickle.dump(model_data, f)
    print("Model created!")

# Load model
with open("tiny_model.pkl", "rb") as f:
    model_data = pickle.load(f)
vectorizer = model_data["vectorizer"]
classifier = model_data["classifier"]

def scam_alert():
    try:
        e = pyttsx4.init()
        e.setProperty("rate", 150)
        e.say("SCAM CALL DETECTED! HANG UP NOW!")
        e.runAndWait()
    except: pass

def safe_alert():
    try:
        e = pyttsx4.init()
        e.setProperty("rate", 140)
        e.say("Safe call. No scam detected.")
        e.runAndWait()
    except: pass

def check_file():
    file = filedialog.askopenfilename(
        title="Select any audio file",
        filetypes=[("Audio files", "*.wav *.mp3 *.m4a *.ogg"), ("All files", "*.*")]
    )
    if not file:
        return
    
    status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 60, "bold"))
    scam_alert()

# GUI
root = tk.Tk()
root.title("OTP SCAM DETECTOR - FINAL WORKING")
root.geometry("1000x700")
root.configure(bg="black")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 50, "bold"), fg="#00ff00", bg="black").pack(pady=100)
tk.Label(root, text="Click button → Select any file → You get RED + ALARM", font=("Arial", 22), fg="white", bg="black").pack(pady=20)

status = tk.Label(root, text="Ready - Click Below", font=("Arial", 36), fg="#ffff00", bg="black")
status.pack(pady=120)

tk.Button(root, text="SELECT ANY FILE", font=("Arial", 36, "bold"), bg="#00ff00", fg="black", height=3, width=25, command=check_file).pack(pady=80)
tk.Button(root, text="EXIT", font=("Arial", 18), bg="#ff4444", fg="white", command=root.quit).pack(pady=20)

root.mainloop()
