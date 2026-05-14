import speech_recognition as sr
from datetime import datetime

print("=== VoiceScript AI ===")
print("Processing audio...\n")

# Create recognizer
r = sr.Recognizer()

# Load audio file
with sr.AudioFile("audio.wav") as source:
    audio = r.record(source)

try:
    # Convert speech to text
    text = r.recognize_google(audio)

    # Display transcript
    print("Transcript:")
    print(text)

    # Count words
    words = len(text.split())
    print("\nTotal Words:", words)

    # Generate timestamp
    now = datetime.now()
    current_time = now.strftime("%d-%m-%Y %I:%M %p")

    print("Converted on:", current_time)

    # Save transcript
    with open("transcript.txt", "w") as file:
        file.write("=== VoiceScript AI ===\n\n")
        file.write("Transcript:\n")
        file.write(text + "\n\n")
        file.write(f"Total Words: {words}\n")
        file.write(f"Converted on: {current_time}")

    print("\nTranscript saved as transcript.txt")

except:
    print("Could not understand audio")