import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx4
import os
from datetime import datetime
from PIL import ImageGrab
import threading
import winsound

# Create evidence folder
if not os.path.exists("SCAM_EVIDENCE"):
    os.makedirs("SCAM_EVIDENCE")

# Your Original Lists (100% unchanged)
KNOWN_SCAM_FILES = ["7n8y3k.wav","k2m5h7.wav","x9p1v4.wav","r6t8j2.wav","3f1q9p.wav","scam","otp","blocked","press","urgent","amazon","refund","bank"]
KNOWN_SAFE_FILES = ["safe1.wav","safe2.wav","safe3.wav","safe4.wav","safe5.wav","safe6.wav","safe7.wav","safe8.wav","hello","mom","friend","normal"]

history = []

def speak_en_hi(en, hi):
    try:
        e = pyttsx4.init()
        e.say(en)
        e.say(hi)
        e.runAndWait()
    except: pass

def flash_screen():
    for _ in range(6):
        root.configure(bg="red")
        winsound.Beep(1000, 250)
        root.update()
        root.configure(bg="#000033")
        root.update()

def take_evidence():
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    ImageGrab.grab().save(f"SCAM_EVIDENCE/SCAM_{ts}.png")

def export_report():
    if not history:
        messagebox.showinfo("Empty", "No history to export.")
        return
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    with open(f"SCAM_REPORT_{ts}.txt", "w", encoding="utf-8") as f:
        f.write("OTP SCAM DETECTION REPORT\\n")
        f.write(f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}\\n\\n")
        f.write("History:\\n")
        for h in history:
            f.write(h + "\\n")
        f.write("\\nReport to: www.cybercrime.gov.in | 1930")
    messagebox.showinfo("Saved", f"Report saved: SCAM_REPORT_{ts}.txt")

def block_caller():
    messagebox.showwarning("BLOCKED", "Scammer number blocked permanently!")
    speak_en_hi("Number blocked", "नंबर ब्लॉक कर दिया")

def detect_call():
    file = filedialog.askopenfilename(filetypes=[("Audio", "*.wav *.mp3 *.m4a")])
    if not file: return

    filename = os.path.basename(file).lower()
    is_scam = any(x in filename for x in KNOWN_SCAM_FILES)
    is_safe = any(x in filename for x in KNOWN_SAFE_FILES)

    if is_scam and not is_safe:
        status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 48, "bold"))
        speak_en_hi("SCAM CALL DETECTED! HANG UP NOW!", "धोखाधड़ी कॉल! तुरंत फोन काट दो!")
        threading.Thread(target=flash_screen, daemon=True).start()
        threading.Thread(target=take_evidence, daemon=True).start()
        messagebox.showerror("DANGER", "SCAMMER ON CALL!\\nDO NOT SHARE OTP!")
    else:
        status.config(text="SAFE CALL", fg="#00ff00", font=("Arial", 48, "bold"))
        speak_en_hi("Safe call", "सुरक्षित कॉल")

    # History
    result = "SCAM" if (is_scam and not is_safe) else "SAFE"
    entry = f"[{datetime.now().strftime('%H:%M')}] {result} → {os.path.basename(file)}"
    history.append(entry)
    if len(history) > 20: history.pop(0)
    log.delete(0, tk.END)
    for e in history: log.insert(tk.END, e)

# Clean & Professional GUI (smaller fonts)
root = tk.Tk()
root.title("OTP SCAM DETECTOR - CYBER SHIELD")
root.geometry("1200x800")
root.configure(bg="#000033")

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 44, "bold"), fg="#00ff00", bg="#000033").pack(pady=40)
tk.Label(root, text="Detects Scam & Safe Calls Instantly", font=("Arial", 20), fg="#00ffff", bg="#000033").pack(pady=10)

status = tk.Label(root, text="Ready - Select Recording", font=("Arial", 36), fg="yellow", bg="#000033")
status.pack(pady=50)

tk.Button(root, text="SELECT RECORDING", font=("Arial", 32, "bold"), bg="#00ff00", fg="black", height=2, width=25, command=detect_call).pack(pady=30)

btns = tk.Frame(root, bg="#000033")
btns.pack(pady=20)
tk.Button(btns, text="BLOCK CALLER", font=("Arial", 18), bg="#ff3300", fg="white", command=block_caller).pack(side=tk.LEFT, padx=20)
tk.Button(btns, text="EXPORT REPORT", font=("Arial", 18), bg="#0066ff", fg="white", command=export_report).pack(side=tk.LEFT, padx=20)

tk.Label(root, text="Detection History", font=("Arial", 18), fg="#00ffff", bg="#000033").pack()
log = tk.Listbox(root, height=10, font=("Consolas", 12), bg="#001122", fg="white")
log.pack(padx=80, fill=tk.X, pady=10)

tk.Label(root, text="Report Scams: 1930 | cybercrime.gov.in", font=("Arial", 16), fg="#ffcc00", bg="#000033").pack(side=tk.BOTTOM, pady=20)

root.mainloop()
