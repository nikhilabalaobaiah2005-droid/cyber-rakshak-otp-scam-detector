import speech_recognition as sr
import pyttsx4
import threading

def alarm():
    e = pyttsx4.init()
    e.setProperty("rate", 150)
    e.say("SCAM CALL DETECTED! HANG UP IMMEDIATELY!")
    e.runAndWait()

r = sr.Recognizer()
mic = sr.Microphone()

print("LISTENING... PLAY THE SCAM AUDIO NOW")
with mic as source:
    r.adjust_for_ambient_noise(source, duration=1)

audio = r.listen(source, phrase_time_limit=15)
print("Processing...")

try:
    text = r.recognize_google(audio, language="en-IN").lower()
    print("Heard:", text)
    if any(word in text for word in ["otp","press","urgent","blocked","verify","immediately","account","suspended"]):
        print("\n" + "="*50)
        print("SCAM DETECTED!!!")
        print("="*50)
        threading.Thread(target=alarm, daemon=True).start()
    else:
        print("Safe call")
except:
    print("Could not understand")
