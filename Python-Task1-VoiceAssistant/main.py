
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import time
from urllib.parse import quote_plus

recognizer = sr.Recognizer()


# Text-to-speech function
def speak(text):
    print("Assistant speaking:", text)

    try:
        engine = pyttsx3.init('sapi5')
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1.0)

        engine.say(text)
        engine.runAndWait()
        engine.stop()

        time.sleep(0.5)

    except Exception as e:
        print("Speech error:", e)


# Listen to user's voice
def listen():

    with sr.Microphone() as source:
        print("\nListening...")

        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        command = text.lower().strip()

        print("You said:", text)

        # Greeting
        if "hello" in command or "hi" in command:
            speak("Hello! How can I help you?")

        # Current time
        elif "time" in command:
            current_time = datetime.datetime.now()
            formatted_time = current_time.strftime("%I:%M %p")
            speak("The current time is " + formatted_time)

        # Current date
        elif "date" in command or "today" in command:
            current_date = datetime.datetime.now()
            formatted_date = current_date.strftime("%A, %B %d, %Y")
            speak("Today's date is " + formatted_date)

        # Open Google
        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        # Open YouTube
        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        # Search the web
        elif command.startswith("search for "):
            topic = command.replace("search for ", "", 1).strip()

            if topic:
                speak("Searching Google for " + topic)
                search_url = "https://www.google.com/search?q=" + quote_plus(topic)
                webbrowser.open(search_url)
            else:
                speak("Please tell me what you want to search for.")

        elif command.startswith("search "):
            topic = command.replace("search ", "", 1).strip()

            if topic:
                speak("Searching Google for " + topic)
                search_url = "https://www.google.com/search?q=" + quote_plus(topic)
                webbrowser.open(search_url)
            else:
                speak("Please tell me what you want to search for.")

        # Exit assistant
        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            return "exit"

        # Unknown command
        else:
            speak("Sorry, I don't know that command. Please try again.")

        return command

    except sr.UnknownValueError:
        print("Sorry, I could not understand.")
        speak("Sorry, I could not understand. Please repeat.")
        return ""

    except sr.RequestError:
        print("Speech recognition service is unavailable.")
        speak("Speech recognition service is unavailable.")
        return ""


# Main program
speak("Hello! I am your voice assistant.")

while True:
    command = listen()

    if command == "exit":
        break
