import time
import datetime
import ctypes
import sys
import os
import traceback

HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
REDIRECT_IP = "127.0.0.1"

WEBSITES = [
    "www.facebook.com", "facebook.com",
    "www.instagram.com", "instagram.com",
    "youtube.com", "www.youtube.com"
]

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

def relaunch_as_admin():
    # Relaunch this script with admin rights, then exit current instance
    script = os.path.abspath(__file__)
    params = f'"{script}"'
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
    sys.exit()

print("Admin:", is_admin())

def main():
    if not is_admin():
        relaunch_as_admin()

    current_time = datetime.datetime.now().strftime("%H:%M")
    stop_time = input("Enter stop time (HH:MM), example 18:30: ").strip()

    print("Current time:", current_time)
    print("Stop time:", stop_time)

    # Turn ON focus mode: block websites
    with open(HOSTS_PATH, "r+", encoding="utf-8") as file:
        content = file.read()
        for website in WEBSITES:
            if website not in content:
                file.write(f"{REDIRECT_IP} {website}\n")

    print("FOCUS MODE TURNED ON (blocked sites)")
    print("Waiting until stop time...")

    # Keep checking until stop time reached
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        if now >= stop_time:
            break
        time.sleep(5)

    # Turn OFF focus mode: unblock websites
    with open(HOSTS_PATH, "r+", encoding="utf-8") as file:
        lines = file.readlines()
        file.seek(0)
        for line in lines:
            if not any(site in line for site in WEBSITES):
                file.write(line)
        file.truncate()

    print("Websites are unblocked")
    input("Press Enter to close...")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("\nFocusMode crashed with an error:\n")
        traceback.print_exc()
        input("\nPress Enter to close...")
