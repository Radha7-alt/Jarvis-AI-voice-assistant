from speech_engine import speak
import speech_recognition
import requests
from bs4 import BeautifulSoup
import datetime
import os
import pyautogui
import random
import webbrowser
from plyer import notification
from pygame import mixer
import speedtest
from GreetMe import greetMe
import subprocess, sys
from FocusGraph import focus_graph
import speedtest
from keyboard import volumeup
from keyboard import volumedown
from Dictapp import openappweb
from Dictapp import closeappweb
from Calculatenumbers import WolfRamAlpha
from Calculatenumbers import Calc
from Whatsapp import sendMessage

for i in range(3):
    a = input("Enter Password to open Jarvis :- ")
    pw_file = open("password.txt","r")
    pw = pw_file.read()
    pw_file.close()
    if (a==pw):
        print("WELCOME RADHA ! PLZ SPEAK [WAKE UP] TO LOAD ME UP")
        break
    elif (i==2 and a!=pw):
        exit()

    elif (a!=pw):
        print("Try Again")

from INTRO import play_gif
play_gif


def takeCommand():
    r = speech_recognition.Recognizer()
    r.pause_threshold = 1
    r.dynamic_energy_threshold = True

    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.adjust_for_ambient_noise(source, duration=0.8)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=4)
        except speech_recognition.WaitTimeoutError:
            # No speech detected in time
            return ""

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

def alarm(query):
    timehere = open("Alarmtext.txt","a")
    timehere.write(query)
    timehere.close()
    os.startfile("alarm.py")


if __name__ == "__main__":
    while True:
        query = takeCommand().lower()
        if not query:
            continue
        if "wake up" in query:
            
            greetMe()

            while True:
                query = takeCommand().lower()
                if not query:
                    continue
                if "go to sleep" in query:
                    speak("Ok Radha , You can me call anytime")
                    break 

                elif "change password" in query:
                    speak("What's the new password")
                    new_pw = input("Enter the new password\n")
                    new_password = open("password.txt","w")
                    new_password.write(new_pw)
                    new_password.close()
                    speak("Done Radha")
                    speak(f"Your new password is{new_pw}")

                elif "schedule my day" in query:
                    tasks = [] #Empty list 
                    speak("Do you want to clear old tasks (Plz speak YES or NO)")
                    query = takeCommand().lower()
                    if "yes" in query:
                        file = open("tasks.txt","w")
                        file.write(f"")
                        file.close()
                        no_tasks = int(input("Enter the no. of tasks :- "))
                        i = 0
                        for i in range(no_tasks):
                            tasks.append(input("Enter the task :- "))
                            file = open("tasks.txt","a")
                            file.write(f"{i}. {tasks[i]}\n")
                            file.close()
                    elif "no" in query:
                        i = 0
                        no_tasks = int(input("Enter the no. of tasks :- "))
                        for i in range(no_tasks):
                            tasks.append(input("Enter the task :- "))
                            file = open("tasks.txt","a")
                            file.write(f"{i}. {tasks[i]}\n")
                            file.close()

                elif "show my schedule" in query:
                    file = open("tasks.txt","r")
                    content = file.read()
                    file.close()
                    mixer.init()
                    mixer.music.load("notification.wav")
                    mixer.music.play()
                    notification.notify(
                        title = "My schedule :-",
                        message = content,
                        timeout = 15
                        )  

                elif "focus mode" in query:
                    a = int(input("Enter focus mode? [1 YES / 2 NO]: "))
                    if a == 1:
                        speak("Focus mode is opening. Check the new admin window and enter the stop time.")
                        
                        p = subprocess.Popen([sys.executable, "FocusMode.py"], creationflags=subprocess.CREATE_NEW_CONSOLE)
                        p.wait()  # pause Jarvis until focus mode ends
                        speak("Focus mode finished.")



                elif "show my focus" in query:
                    
                    focus_graph()

                elif "translate" in query:
                    from Translator import translategl
                    query = query.replace("jarvis","")
                    query = query.replace("translate","")
                    translategl(query)
                  
                elif "open" in query:   
                    query = query.replace("open","")
                    query = query.replace("jarvis","")
                    pyautogui.press("super")
                    pyautogui.typewrite(query)
                    pyautogui.sleep(2)
                    pyautogui.press("enter") 

                elif "internet speed" in query:
                    try:
                        
                        wifi = speedtest.Speedtest()
                        wifi.get_best_server()

                        download_net = wifi.download() / 1_000_000  # Mbps
                        upload_net = wifi.upload() / 1_000_000      # Mbps

                        print(f"Download: {download_net:.2f} Mbps")
                        print(f"Upload: {upload_net:.2f} Mbps")

                        speak(f"WiFi download speed is {download_net:.2f} megabits per second")
                        speak(f"WiFi upload speed is {upload_net:.2f} megabits per second")

                    except Exception as e:
                         print("Speedtest error:", e)
                         speak("Sorry Radha, I couldn't access the speed test right now. Please try again later.")

                elif "play a game" in query:
                    from game import game_play
                    game_play()

                elif "screenshot" in query: 
                     im = pyautogui.screenshot()
                     im.save("ss.jpg")

                elif "click my photo" in query:
                    pyautogui.press("super")
                    pyautogui.typewrite("camera")
                    pyautogui.press("enter")
                    pyautogui.sleep(2)
                    speak("SMILE")
                    pyautogui.press("enter")

                elif "hello" in query:
                    speak("Hello Radha, how are you ?")
                elif "i am fine" in query:
                    speak("that's great, Radha")
                elif "how are you" in query:
                    speak("Perfect, Radha")
                elif "thank you" in query:
                    speak("you are welcome, Radha")

                elif "tired" in query:
                    speak("Playing your favourite songs, sir")
                    a = (1,2,3) # You can choose any number of songs (I have only choosen 3)
                    b = random.choice(a)
                    if b==1:
                        webbrowser.open("https://www.youtube.com/watch?v=rgGDTO8g2Pg&t=1670s")

                elif "pause" in query:
                    pyautogui.press("k")
                    speak("video paused")
                elif "play" in query:
                    pyautogui.press("k")
                    speak("video played")
                elif "mute" in query:
                    pyautogui.press("m")
                    speak("video muted")

                elif "volume up" in query:                    
                    speak("Turning volume up,Radha")
                    volumeup()
                elif "volume down" in query:                    
                    speak("Turning volume down, Radha")
                    volumedown()

                elif "open" in query:                    
                    openappweb(query)
                elif "close" in query:
                    closeappweb(query)

                elif "google" in query:
                    from SearchNow import searchGoogle
                    searchGoogle(query)
                elif "youtube" in query:
                    from SearchNow import searchYoutube
                    searchYoutube(query)
                elif "wikipedia" in query:
                    from SearchNow import searchWikipedia
                    searchWikipedia(query)

                elif "news" in query:
                    from NewsRead import latestnews
                    latestnews()

                elif "calculate" in query:
                    query = query.replace("calculate","")
                    query = query.replace("jarvis","")
                    Calc(query)

                elif "whatsapp" in query:
                    sendMessage()


                elif "temperature" in query or "weather" in query:
                    from weather import get_temp_san_marcos
                    result = get_temp_san_marcos()
                    if result is None:
                        speak("Sorry Radha, I couldn't fetch the weather right now.")
                    else:
                        temp_c, wind = result
                        temp_f = (temp_c * 9/5) + 32
                        speak(f"The temperature in San Marcos is {temp_f:.1f} degrees Fahrenheit.")

                
                elif "set an alarm" in query:
                    print("input time example:- 10 and 10 and 10")
                    speak("Set the time")
                    a = input("Please tell the time :- ")
                    alarm(a)
                    speak("Done,Radha")

                elif "the time" in query:
                    strTime = datetime.datetime.now().strftime("%H:%M")    
                    speak(f"Radha, the time is {strTime}")

                elif "finally sleep" in query:
                    speak("Going to sleep,Radha")
                    exit()

                elif "remember that" in query:
                    rememberMessage = query.replace("jarvis", "").replace("remember that", "").strip()
                    if rememberMessage:
                        speak("You told me to remember that " + rememberMessage)
                        with open("Remember.txt", "w", encoding="utf-8") as remember:  # overwrite
                            remember.write(rememberMessage)
                    else:
                        speak("What should I remember?")

                elif "what do you remember" in query:
                    try:
                        with open("Remember.txt", "r", encoding="utf-8") as remember:
                            msg = remember.read().strip()
                        if msg:
                            speak("You told me to remember that " + msg)
                        else:
                            speak("You haven't told me to remember anything yet.")
                    except FileNotFoundError:
                        speak("You haven't told me to remember anything yet.")


                elif "shutdown the system" in query:
                    speak("Are You sure you want to shutdown")
                    shutdown = input("Do you wish to shutdown your computer? (yes/no)")
                    if shutdown == "yes":
                        os.system("shutdown /s /t 1")

                    elif shutdown == "no":
                        break

                