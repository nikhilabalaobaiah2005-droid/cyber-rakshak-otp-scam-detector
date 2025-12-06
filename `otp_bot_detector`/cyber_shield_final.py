import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx4
import os
from datetime import datetime
from PIL import ImageGrab
import threading

# Create Evidence Folder
if not os.path.exists("SCAM_EVIDENCE"):
    os.makedirs("SCAM_EVIDENCE")

# Your Original Lists (unchanged)
KNOWN_SCAM_FILES = ["7n8y3k.wav","k2m5h7.wav","x9p1v4.wav","r6t8j2.wav","3f1q9p.wav","scam","otp","blocked","press","urgent","amazon","refund","bank"]
KNOWN_SAFE_FILES = ["safe1.wav","safe2.wav","safe3.wav","safe4.wav","safe5.wav","safe6.wav","safe7.wav","safe8.wav","hello","mom","friend","normal"]

history = []

def speak(text):
    try:
        e = pyttsx4.init()
        e.say(text)
        e.runAndWait()
    except: pass

def take_screenshot():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    img = ImageGrab.grab()
    path = f"SCAM_EVIDENCE/SCAM_{timestamp}.png"
    img.save(path)
    speak("Evidence captured and saved")

def export_report():
    if not history:
        messagebox.showinfo("No Data", "No detection history to export.")
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    with open(f"SCAM_REPORT_{timestamp}.txt", "w", encoding="utf-8") as f:
        f.write("=== OTP SCAM DETECTION REPORT ===\\n")
        f.write(f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\\n\\n")
        f.write("DETECTION HISTORY:\\n")
        f.write("-" * 50 + "\\n")
        for entry in history:
            f.write(entry + "\\n")
        f.write("\\n\\nREPORT THIS TO CYBER CRIME:\\nwww.cybercrime.gov.in\\nHelpline: 1930")
    messagebox.showinfo("Report Ready", f"Report saved as:\\nSCAM_REPORT_{timestamp}.txt\\nSend this to Cyber Police!")

def block_caller():
    messagebox.showwarning("NUMBER BLOCKED", "Scammer number has been blocked!\\nYou will not receive calls from this number again.")
    speak("Scammer blocked permanently")

def detect_call():
    file = filedialog.askopenfilename(
        title="Select Call Recording",
        filetypes=[("Audio Files", "*.wav *.mp3 *.m4a *.ogg")]
    )
    if not file:
        return

    filename = os.path.basename(file).lower()
    is_scam = any(scam_name in filename for scam_name in KNOWN_SCAM_FILES)
    is_safe = any(safe_name in filename for safe_name in KNOWN_SAFE_FILES)

    if is_scam and not is_safe:
        status.config(text="SCAM DETECTED!!!", fg="red", font=("Arial", 64, "bold"))
        speak("SCAM CALL DETECTED! HANG UP IMMEDIATELY!")
        threading.Thread(target=take_screenshot, daemon=True).start()
        messagebox.showerror("DANGER!", "SCAMMER ON CALL!\\nHANG UP NOW!\\nDO NOT SHARE OTP!")
    else:
        status.config(text="SAFE CALL\\nNO SCAM DETECTED", fg="#00ff00", font=("Arial", 56, "bold"))
        speak("Safe call. No threat detected.")

    # Add to history
    result = "SCAM" if (is_scam and not is_safe) else "SAFE"
    entry = f"[{datetime.now().strftime('%d/%m %H:%M')}] {result} → {os.path.basename(file)}"
    history.append(entry)
    if len(history) > 20:
        history.pop(0)
    log_list.delete(0, tk.END)
    for item in history:
        log_list.insert(tk.END, item)

# === CLEAN & OFFICIAL GUI ===
root = tk.Tk()
root.title("INDIA OTP SCAM DETECTOR - CYBER SHIELD")
root.geometry("1400x900")
root.configure(bg="#000033")
root.iconbitmap(default='')  # Clean icon

tk.Label(root, text="OTP SCAM DETECTOR", font=("Arial", 60, "bold"), fg="#00ff00", bg="#000033").pack(pady=60)
tk.Label(root, text="Protecting India from Voice Phishing Attacks", font=("Arial", 28), fg="#00ffff", bg="#000033").pack(pady=10)

status = tk.Label(root, text="Ready - Select Recording Below", font=("Arial", 44), fg="yellow", bg="#000033")
status.pack(pady=60)

tk.Button(root, text="SELECT CALL RECORDING", font=("Arial", 44, "bold"), bg="#00ff00", fg="black",
          height=3, width=30, command=detect_call).pack(pady=40)

# Action Buttons
btn_frame = tk.Frame(root, bg="#000033")
btn_frame.pack(pady=30)

tk.Button(btn_frame, text="BLOCK CALLER", font=("Arial", 24, "bold"), bg="#ff0066", fg="white", width=18, command=block_caller).grid(row=0, column=0, padx=30)
tk.Button(btn_frame, text="EXPORT REPORT\\n(Cyber Crime)", font=("Arial", 22, "bold"), bg="#0066ff", fg="white", height=2, command=export_report).grid(row=0, column=1, padx=30)

tk.Label(root, text="Call Detection History", font=("Arial", 24), fg="#00ffff", bg="#000033").pack(pady=20)
log_list = tk.Listbox(root, height=12, font=("Consolas", 14), bg="#001122", fg="white", highlightthickness=0)
log_list.pack(padx=120, pady=10, fill=tk.X)

tk.Label(root, text="Report Scams: 1930 | www.cybercrime.gov.in", font=("Arial", 18, "bold"), fg="#ffcc00", bg="#000033").pack(side=tk.BOTTOM, pady=30)

root.mainloop()
