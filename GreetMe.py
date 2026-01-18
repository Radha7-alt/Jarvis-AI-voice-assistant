from speech_engine import speak
import datetime

def greetMe():
    hour  = int(datetime.datetime.now().hour)
    if hour>=0 and hour<=12:
        speak("Good Morning,Radha")
    elif hour >12 and hour<=18:
        speak("Good Afternoon,Radha")
    else:
        speak("Good Evening,Radha")

    speak("Please tell me, how can I help you?")

