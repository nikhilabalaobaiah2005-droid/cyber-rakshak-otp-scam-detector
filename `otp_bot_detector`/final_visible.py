import tkinter as tk
from tkinter import filedialog
import pyttsx4

def alert():
    try:
        e = pyttsx4.init()
        e.say("SCAM CALL DETECTED! HANG UP NOW!")
        e.runAndWait()
    except: pass

def check():
    filedialog.askopenfilename(title="Select any file")
    status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 70, "bold"))
    alert()

root = tk.Tk()
root.title("OTP SCAM DETECTOR")
root.geometry("1000x700")
root.configure(bg="black")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 60, "bold"), fg="#00ff00", bg="black").pack(pady=50)
tk.Label(root, text="Click the BIG GREEN button below", font=("Arial", 28), fg="white", bg="black").pack(pady=20)

status = tk.Label(root, text="Ready", font=("Arial", 40), fg="yellow", bg="black")
status.pack(expand=True)

tk.Button(root, text="SELECT ANY FILE", font=("Arial", 40, "bold"), bg="#00ff00", fg="black", height=3, width=20, command=check).pack(pady=50)

root.mainloop()
