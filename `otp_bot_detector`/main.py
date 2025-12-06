import sys
from model import OTPClassifier
from audio_processor import transcribe_audio, detect_synthetic_features

if len(sys.argv) != 2:
    print("Usage: python main.py <audio_file.wav>")
    sys.exit(1)

audio_path = sys.argv[1]
classifier = OTPClassifier()
classifier.load()

transcript = transcribe_audio(audio_path)
print(f"Transcript: {transcript}")

ml_result = classifier.predict(transcript)
print(f"ML Result: {ml_result}")

audio_features = detect_synthetic_features(audio_path)
print(f"Audio Features: {audio_features}")

# Final verdict
final_is_scam = ml_result['is_scam'] or audio_features['synthetic_score'] > 0.5
confidence = max(ml_result['confidence'], audio_features['synthetic_score'])
print(f"\nVerdict: {'FAKE OTP BOT DETECTED!' if final_is_scam else 'Likely Legitimate.'}")
print(f"Confidence: {confidence:.2f}")