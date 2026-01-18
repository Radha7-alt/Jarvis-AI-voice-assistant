from fnmatch import translate
from time import sleep
from googletrans import Translator
import googletrans 
from gtts import gTTS
import googletrans
import speech_recognition 
import os
from playsound import playsound
import time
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

def translategl(query):
    speak("SURE Radha")
    print(googletrans.LANGUAGES)
    translator = Translator()
    speak("Choose the language in which you want to translate")
    b = input("To_Lang :- ")   
    text_to_translate = translator.translate(query,src = "auto",dest= b,)
    text = text_to_translate.text
    try : 
        speakgl = gTTS(text=text, lang=b, slow= False)
        speakgl.save("voice.mp3")
        playsound("voice.mp3")
        
        time.sleep(5)
        os.remove("voice.mp3")
    except:
        print("Unable to translate")

