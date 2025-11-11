import speech_recognition as sr
import pyttsx3

# --- initialise text-to-speech ---
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

# --- main wake-word loop ---
r = sr.Recognizer()
mic = sr.Microphone()

speak("System online. Say 'wake up Jarvis' to activate me.")

while True:
    with mic as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        audio = r.listen(source, phrase_time_limit=4)

    try:
        text = r.recognize_google(audio).lower()
        print(f"You said: {text}")

        if "wake up jarvis" in text:
            speak("Yes sir, I'm listening.")
            # here you can later call your admin/user menu
        elif "exit jarvis" in text or "go to sleep" in text:
            speak("Goodbye sir.")
            break

    except sr.UnknownValueError:
        # couldn't understand speech; just loop again
        continue