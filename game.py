import speech_recognition
import random
from speech_engine import speak


def takeCommand(timeout=5, phrase_time_limit=4):
    """
    Listens to the microphone and returns recognized speech as text.
    Returns "" on timeout / unknown speech / network issues (so the game won't crash).
    """
    r = speech_recognition.Recognizer()
    r.pause_threshold = 1
    r.dynamic_energy_threshold = True

    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.adjust_for_ambient_noise(source, duration=0.8)

        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except speech_recognition.WaitTimeoutError:
            print("No speech detected (timeout).")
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


def game_play(rounds=5):
    speak("Lets Play ROCK PAPER SCISSORS !!")
    print("LETS PLAYYYYYYYYYYYYYY")

    i = 0
    Me_score = 0
    Com_score = 0

    choices = ("rock", "paper", "scissors")

    while i < rounds:
        com_choose = random.choice(choices)

        query = takeCommand().lower().strip()
        if not query:
            speak("I didn't catch that. Say rock, paper, or scissors.")
            continue

        # normalize "scissor" -> "scissors"
        if query == "scissor":
            query = "scissors"

        if query not in choices:
            speak("Please say rock, paper, or scissors.")
            continue

        # Decide winner
        if query == com_choose:
            speak(com_choose)
            print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
        elif (query == "rock" and com_choose == "scissors") or \
             (query == "paper" and com_choose == "rock") or \
             (query == "scissors" and com_choose == "paper"):
            speak(com_choose)
            Me_score += 1
            print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
        else:
            speak(com_choose)
            Com_score += 1
            print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")

        i += 1

    speak(f"Game Over. Final score is You {Me_score} and Computer {Com_score}")
    print(f"FINAL SCORE :- ME :- {Me_score} : COM :- {Com_score}")
