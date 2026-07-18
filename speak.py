import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty("voices")
print("Available voices:", len(voices))

for i, voice in enumerate(voices):
    print(f"{i}: {voice.name}")

engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

engine.say("Testing. Can you hear me?")
engine.runAndWait()