from model import OTPClassifier

# Load sample data
with open('data/scam_transcripts.txt', 'r') as f:
    scam_texts = [line.strip() for line in f if line.strip()]

with open('data/legit_transcripts.txt', 'r') as f:
    legit_texts = [line.strip() for line in f if line.strip()]

classifier = OTPClassifier()
classifier.train(scam_texts, legit_texts)
print("Model trained and saved!")