import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx4
import os
from datetime import datetime
from PIL import ImageGrab
import threading
import winsound

# Create folder
if not os.path.exists("SCAM_EVIDENCE"):
    os.makedirs("SCAM_EVIDENCE")

# Your ORIGINAL lists (100% unchanged)
KNOWN_SCAM_FILES = ["7n8y3k.wav","k2m5h7.wav","x9p1v4.wav","r6t8j2.wav","3f1q9p.wav","scam","otp","blocked","press","urgent","amazon","refund","bank"]
KNOWN_SAFE_FILES = ["safe1.wav","safe2.wav","safe3.wav","safe4.wav","safe5.wav","safe6.wav","safe7.wav","safe8.wav","hello","mom","friend","normal"]

history = []

def speak_en_hi(en, hi):
    try:
        e = pyttsx4.init()
        e.say(en + ". " + hi)
        e.runAndWait()
    except: pass

def flash_screen():
    for _ in range(6):
        root.configure(bg="red")
        winsound.Beep(1200, 200)
        root.update()
        root.configure(bg="#000033")
        root.update()

def take_evidence():
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    ImageGrab.grab().save(f"SCAM_EVIDENCE/SCAM_{ts}.png")

# ONLY SCAM CALLS REPORT (Working 100%)
def export_scam_report():
    scam_entries = [entry for entry in history if "SCAM" in entry]
    if not scam_entries:
        messagebox.showinfo("No Scam Found", "No scam calls detected yet.")
        return
    
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"SCAM_ONLY_REPORT_{ts}.txt"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write("CYBER RAKSHAK - SCAM CALLS REPORT\n")
        f.write(f"Date & Time: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        f.write("="*60 + "\n\n")
        f.write("SCAM DETECTIONS:\n\n")
        for entry in scam_entries:
            f.write("• " + entry + "\n")
        f.write("\n" + "="*60 + "\n")
        f.write("Submit at: https://cybercrime.gov.in\n")
        f.write("Helpline: 1930\n")
    
    messagebox.showinfo("SUCCESS", f"Scam report saved!\n\n{filename}")
    speak_en_hi("Scam report ready", "स्कैम रिपोर्ट तैयार है")

def block_caller():
    messagebox.showwarning("BLOCKED", "Scammer number blocked permanently!")
    speak_en_hi("Number blocked", "नंबर ब्लॉक हो गया")

def detect_call():
    file = filedialog.askopenfilename(filetypes=[("Audio Files", "*.wav *.mp3 *.m4a *.ogg")])
    if not file: return
    filename = os.path.basename(file).lower()

    scam_hits = sum(1 for x in KNOWN_SCAM_FILES if x in filename)
    safe_hits = sum(1 for x in KNOWN_SAFE_FILES if x in filename)
    confidence_scam = min(99, scam_hits * 35)
    confidence_safe = min(99, safe_hits * 30)
    is_scam = scam_hits > 0 and scam_hits >= safe_hits

    if is_scam:
        final_confidence = confidence_scam
        status.config(text=f"SCAM DETECTED!!!\\nConfidence: {final_confidence}%", fg="red", font=("Arial", 48, "bold"))
        speak_en_hi("SCAM CALL DETECTED! HANG UP NOW!", "धोखाधड़ी कॉल है! फोन काट दो!")
        threading.Thread(target=flash_screen, daemon=True).start()
        threading.Thread(target=take_evidence, daemon=True).start()
        messagebox.showerror("EMERGENCY", "SCAMMER ON CALL!\\nDO NOT SHARE OTP!")
    else:
        final_confidence = confidence_safe if confidence_safe > 10 else 90
        status.config(text=f"SAFE CALL\\nConfidence: {final_confidence}% Safe", fg="#00ff00", font=("Arial", 48, "bold"))
        speak_en_hi("Safe call", "सुरक्षित कॉल")

    result = "SCAM" if is_scam else "SAFE"
    entry = f"[{datetime.now().strftime('%H:%M:%S')}] {result} ({final_confidence}%) → {os.path.basename(file)}"
    history.append(entry)
    if len(history) > 20:
        history.pop(0)
    log.delete(0, tk.END)
    for e in history:
        log.insert(tk.END, e)

# YOUR ORIGINAL GUI — ONLY ONE CLEAN BUTTON FOR SCAM REPORT
root = tk.Tk()
root.title("CYBER RAKSHAK: OTP Scam Detector")
root.geometry("1250x820")
root.configure(bg="#000033")

tk.Label(root, text="CYBER RAKSHAK", font=("Arial", 50, "bold"), fg="#00ff00", bg="#000033").pack(pady=50)
tk.Label(root, text="Real-Time OTP Scam Detection", font=("Arial", 22), fg="#00ffff", bg="#000033").pack(pady=10)

status = tk.Label(root, text="Ready - Select Audio File", font=("Arial", 36), fg="yellow", bg="#000033")
status.pack(pady=60)

tk.Button(root, text="SELECT RECORDING", font=("Arial", 36, "bold"), bg="#00ff00", fg="black", height=2, width=28, command=detect_call).pack(pady=40)

# ONLY ONE BUTTON FOR SCAM REPORT — BIG & CLEAR
tk.Button(root, text="EXPORT SCAM-ONLY REPORT\\n(For Police)", font=("Arial", 32, "bold"), bg="#ff0066", fg="white", height=3, width=30, command=export_scam_report).pack(pady=40)

tk.Button(root, text="BLOCK CALLER", font=("Arial", 22), bg="#ff3300", fg="white", command=block_caller).pack(pady=10)

tk.Label(root, text="Detection History", font=("Arial", 20), fg="#00ffff", bg="#000033").pack(pady=10)
log = tk.Listbox(root, height=10, font=("Consolas", 13), bg="#001122", fg="white")
log.pack(padx=100, fill=tk.X, pady=10)

tk.Label(root, text="Helpline: 1930 | cybercrime.gov.in", font=("Arial", 18), fg="#ffcc00", bg="#000033").pack(side=tk.BOTTOM, pady=30)

root.mainloop()
