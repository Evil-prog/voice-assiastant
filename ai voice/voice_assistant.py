# SIMPLE VOICE CONTROLLED ASSISTANT (BEGINNER FRIENDLY)

import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

def process_command(command):

    if "hi" in command or "hello" in command:
        speak("hello nice to meet you")

    elif "what are you doing" in command:
        speak("listening to you")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak("The time is " + time)

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "exit" in command:
        speak("Goodbye")
        exit()

    else:
        speak("I did not understand")

while True:
    command = take_command()
    process_command(command)