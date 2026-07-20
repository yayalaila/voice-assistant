import speech_recognition as sr

def main():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening... please speak.")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
            print("Audio recorded.")
    except sr.WaitTimeoutError:
        print("No speech detected.")
        return
    except OSError as exc:
        print(f"Microphone error: {exc}")
        return

    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as exc:
        print(f"Speech recognition service error: {exc}")

if __name__ == "__main__":
    main()