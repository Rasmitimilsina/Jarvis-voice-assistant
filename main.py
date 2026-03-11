import speech_recognition as sr
import webbrowser
import pyttsx3

# Initialize recognizer and TTS engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Function to speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to process commands
def processcommand(command):
    c = command.lower()
    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "open facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
    else:
        speak("Command not recognized")

if __name__ == "__main__":
    speak("Initializing Jarvis...")
    print("Jarvis is ready!")

    while True:
        try:
            # Listen for wake word
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            try:
                word = recognizer.recognize_google(audio)
                print("You said:", word)
            except sr.UnknownValueError:
                continue  # nothing understood, go back to listening
            except sr.RequestError:
                speak("Check your internet connection")
                continue

            # Wake word detected
            if word.lower() == "jarvis":
                speak("Yes, I am listening")
                print("Jarvis active... Say 'stop' to go back to sleep mode.")

                # Continuous command loop
                while True:
                    with sr.Microphone() as source:
                        print("Listening for command...")
                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
                    try:
                        command = recognizer.recognize_google(audio)
                        print("Command:", command)

                        if "stop" in command.lower():
                            speak("Going back to sleep mode")
                            break  # exit command loop

                        processcommand(command)

                    except sr.UnknownValueError:
                        speak("Sorry, I did not understand that")
                    except sr.RequestError:
                        speak("Could not process your request")

        except Exception as e:
            print("Error:", e)