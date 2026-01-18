🌟 Jarvis AI Voice Assistant (Python)

    A fully functional AI voice assistant built in Python inside a virtual environment.
    This project includes speech recognition, text-to-speech, automation, app launching, translation, mini-games, system control, weather, focus tracking, notifications, and a fully animated GUI intro — all inspired by the JARVIS system from Iron Man.

    This is a complete personal assistant, built from scratch using Python.

🚀 Features

🎤 Speech Recognition

    Listens continuously using your microphone

    Supports wake word “wake up”

    Handles noisy input, timeouts, and unknown speech gracefully

🗣️ Text-to-Speech

    Speaks responses using a stable pyttsx3 configuration

    Restarts engine automatically if needed

    Personalized greetings based on time (“Good Morning/Afternoon/Evening, Radha”)

🧠 Core Abilities
🔍 Search & Information

    Google search

    YouTube search

    Wikipedia search

    Live weather from Open-Meteo API

    System time, date, and temperature

    Reads news

📂 System & Application Control

    Using Dictapp.py

    Open apps: CMD, Paint, Word, Excel, Chrome, VS Code, PowerPoint

    Open websites by voice (e.g., “open google.com”)

    Close applications by name

    Close 1–5 browser tabs via voice

    Launch and interact with Windows system apps

🖥️ Automation

    Take screenshots

    Click photo using Windows Camera

    Increase or decrease system volume

    Mute/unmute YouTube

    Play/pause videos

    Open any Windows app using Start Menu automation

    Shutdown system with confirmation

☎️ Messaging

    Send automated WhatsApp messages

⏰ Tasks & Productivity

    Add daily schedule

    Show schedule with desktop notification + sound

    Focus mode (opens separate admin-level window via subprocess)

    Display productivity graph using matplotlib (FocusGraph.py)

    View focus history visually

☁️ Weather Module (weather.py)

    Real-time temperature for San Marcos using Open-Meteo API

🌐 Translation

    Translate text into any language

    Supports user-selected target language

    Handles errors safely

🎮 Mini Game: Rock-Paper-Scissors

    Fully voice-controlled

    Tracks score

    Handles invalid input

    Lets user exit the game anytime

🧠 Memory System

    Jarvis remembers the latest thing you tell

    “What do you remember?” returns only the newest memory

    Memory stored in a text file

🔐 Password System

    Jarvis requires a password to start

    Password stored in password.txt

    Change password through voice command

🎬 Boot-Up Animation — INTRO.py

    Jarvis starts with a fully animated GUI intro:

    Plays an Iron-Man-style GIF animation

    Plays startup sound using pygame.mixer

    Displays in a Tkinter window

    Closes automatically after animation finishes

    This creates a cinematic boot-up sequence before Jarvis becomes active.