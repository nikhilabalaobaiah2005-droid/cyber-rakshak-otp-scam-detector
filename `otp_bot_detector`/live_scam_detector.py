import speech_recognition as sr
import pyttsx4
import threading
import time
from model import OTPClassifier
from audio_processor import detect_synthetic_features

# Load AI model
classifier = OTPClassifier()
classifier.load()

# Text-to-speech alarm
engine = pyttsx4.init()
engine.setProperty('rate', 150)

def speak_alert():
    engine.say("WARNING! SCAM CALL DETECTED! HANG UP IMMEDIATELY!")
    engine.runAndWait()

print("LIVE SCAM DETECTOR STARTED! Listening to your microphone...")
print("Put your phone near the speaker when you get a call...\n")

r = sr.Recognizer()
mic = sr.Microphone()

with mic as source:
    r.adjust_for_ambient_noise(source)

while True:
    try:
        print("Listening...")
        with mic as source:
            audio = r.listen(source, timeout=None, phrase_time_limit=8)
        
        # Save temporary file for analysis
        with open("temp_live.wav", "wb") as f:
            f.write(audio.get_wav_data())
        
        # Transcribe
        transcript = ""
        try:
            transcript = r.recognize_sphinx(audio).lower()
        except:
            transcript = ""
        
        if transcript:
            print(f"Heard: {transcript}")
            result = classifier.predict(transcript)
            synth = detect_synthetic_features("temp_live.wav")
            
            is_scam = result['is_scam'] or synth['synthetic_score'] > 0.5
            confidence = max(result['confidence'], synth['synthetic_score'])
            
            if is_scam and confidence > 0.4:
                print("\n" + "="*60)
                print("SCAM CALL DETECTED!")
                print(f"Confidence: {confidence:.2%}")
                print("="*60 + "\n")
                threading.Thread(target=speak_alert, daemon=True).start()
            else:
                print(f"? Safe (confidence {confidence:.2%})\n")
        else:
            print("? No speech detected\n")
            
    except KeyboardInterrupt:
        print("\nLive detector stopped. Stay safe!")
        break
    except Exception as e:
        print(f"Error: {e}")
