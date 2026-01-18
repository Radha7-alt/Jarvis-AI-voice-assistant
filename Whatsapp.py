import pywhatkit
import datetime
import speech_recognition
import webbrowser
from bs4 import BeautifulSoup
from time import sleep
import os 
from datetime import timedelta
from datetime import datetime
from speech_engine import speak

def takeCommand():
    r = speech_recognition.Recognizer()
    r.pause_threshold = 1
    r.dynamic_energy_threshold = True

    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.adjust_for_ambient_noise(source, duration=0.8)
        audio = r.listen(source, timeout=5, phrase_time_limit=4)

    try:
        print("Understanding..")
        query = r.recognize_google(audio, language="en-IN")
        print(f"You Said: {query}\n")
        return query
    except speech_recognition.UnknownValueError:
        print("I couldn't understand.")
        return ""
    except speech_recognition.RequestError as e:
        print("Network error:", e)
        return ""

strTime = int(datetime.now().strftime("%H"))
update = int((datetime.now()+timedelta(minutes = 2)).strftime("%M"))

def sendMessage():
    speak("Who do you want to message")
    a = int(input('''Person 1 - 1
    Person 2 - 2'''))
    if a == 1:
        speak("What's the message")
        message = str(input("Enter the message- "))
        pywhatkit.sendwhatmsg("+91000000000",message,time_hour=strTime,time_min=update)
    elif a==2:
        pass
