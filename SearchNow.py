import speech_recognition
import pywhatkit
import wikipedia
import webbrowser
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

query = takeCommand().lower()


def searchGoogle(query):
    if "google" in query:
        import wikipedia as googleScrap
        query = query.replace("jarvis","")
        query = query.replace("google search","")
        query = query.replace("google","")
        speak("This is what I found on google")

        try:
            pywhatkit.search(query)
            result = googleScrap.summary(query,1)
            speak(result)

        except:
            speak("No speakable output available")

def searchYoutube(query):
    if "youtube" in query:
        speak("This is what I found for your search!") 
        query = query.replace("youtube search","")
        query = query.replace("youtube","")
        query = query.replace("jarvis","")
        web  = "https://www.youtube.com/results?search_query=" + query
        webbrowser.open(web)
        pywhatkit.playonyt(query)
        speak("Done, Sir")

def searchWikipedia(query):
    if "wikipedia" in query:
        speak("Searching from wikipedia....")
        query = query.replace("wikipedia","")
        query = query.replace("search wikipedia","")
        query = query.replace("jarvis","")
        results = wikipedia.summary(query,sentences = 2)
        speak("According to wikipedia..")
        print(results)
        speak(results)
