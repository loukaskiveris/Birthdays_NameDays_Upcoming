#!/usr/bin/env python3

import os
from datetime import timedelta, date
import subprocess
import requests
import re
from html import unescape

days_ahead = 5

number_to_word = {
    0: "zero",
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten"
}

#file_path = r"C:\Users\gabgong\Desktop\Birthdays.txt"

file_path = "Birthdays.txt"

NTFY_TOPIC = "gabgongs_birth_dates_cheatsheet"

EORTOLOGIO_RSS = "https://www.eortologio.net/widget.php"


#def notify(message):
#    print(f"DEBUG: {message}")
#
#    # Windows notification using PowerShell
#    ps_command = (
#        "Add-Type -AssemblyName PresentationFramework; "
#        f'[System.Windows.MessageBox]::Show("{message}", "Birthday Reminder")'
#    )
#
#    subprocess.run(
#        ["powershell", "-NoProfile", "-Command", ps_command],
#        check=False
#    )

#def notify(message):
#    print(f"DEBUG: {message}")
#
#    # Windows notification
#    ps_command = (
#        "Add-Type -AssemblyName PresentationFramework; "
#        f'[System.Windows.MessageBox]::Show("{message}", "Birthday Reminder")'
#    )
#
#    subprocess.run(
#        ["powershell", "-NoProfile", "-Command", ps_command],
#        check=False
#    )
    
#def notify(message):
#    print(f"DEBUG: {message}")
#
#    try:
#        response = requests.post(
#            f"https://ntfy.sh/{NTFY_TOPIC}",
#            data=message.encode("utf-8"),
#            timeout=10
#        )
#
#        if response.ok:
#            print("DEBUG: ntfy notification sent successfully")
#        else:
#            print(
#                f"DEBUG: ntfy returned HTTP {response.status_code}"
#            )
#
#    except requests.RequestException as e:
#        print(f"DEBUG: Failed to send ntfy notification: {e}")
#
#    # Phone notification via ntfy
#    try:
#        response = requests.post(
#            f"https://ntfy.sh/{NTFY_TOPIC}",
#            data=message.encode("utf-8"),
#            timeout=10
#        )
#
#        if response.ok:
#            print("DEBUG: ntfy notification sent successfully")
#        else:
#            print(
#                f"DEBUG: ntfy returned HTTP {response.status_code}"
#            )
#
#    except requests.RequestException as e:
#        print(f"DEBUG: Failed to send ntfy notification: {e}")

def notify(message):
    print(f"DEBUG: {message}")

    try:
        response = requests.post(
            f"https://ntfy.sh/{NTFY_TOPIC}",
            data=message.encode("utf-8"),
            timeout=10
        )

        if response.ok:
            print("DEBUG: ntfy notification sent successfully")
        else:
            print(
                f"DEBUG: ntfy returned HTTP {response.status_code}"
            )

    except requests.RequestException as e:
        print(f"DEBUG: Failed to send ntfy notification: {e}")

def get_today_name_days():

    try:
        response = requests.get(
            "https://www.eortologio.net/widget.php",
            timeout=10
        )
        response.raise_for_status()

        html = response.text

        # Extract text from the widget
        text = re.sub(r'<[^>]+>', ' ', html)
        text = unescape(text)
        text = re.sub(r'\s+', ' ', text).strip()

        # Find the section between "Σήμερα" and the first future date
        match = re.search(
            r'Σήμερα\s*(.*?)\s*\d{1,2}\s+(?:Αυγ|Σεπ|Οκτ|Νοε|Δεκ|Ιαν|Φεβ|Μαρ|Απρ|Μαΐ|Ιουν|Ιουλ)',
            text,
            re.DOTALL
        )

        if match:

            names = match.group(1).strip()

            if names:
                print(f"DEBUG: Today's name days: {names}")
                return names

        print("DEBUG: Could not extract today's name days.")

        return None

    except requests.RequestException as e:

        print(f"DEBUG: Failed to get today's name days: {e}")

        return None

def check_birthday():

    days = [
        (date.today() + timedelta(days=i)).strftime('%d/%m')
        for i in range(days_ahead + 1)
    ]

    day_labels = [
        "Today is",
        "Tomorrow is"
    ] + [
        f"In {number_to_word[i]} days is"
        for i in range(2, days_ahead + 1)
    ]

    if not os.path.exists(file_path):
        notify(
            f"The file at {file_path} does not exist. "
            "Please check the path."
        )
        return

    with open(file_path, 'r', encoding='utf-8') as lookup_file:
        entries = lookup_file.readlines()

    bday_flag = False

    for day, label in zip(days, day_labels):

        for entry in entries:

            if day in entry:

                line = entry.split()

                if len(line) < 2:
                    continue

                if line[1] == "Γιορτή":

                    name = ' '.join(line[2:]).strip()

                    notify(
                        f"{label} {name}'s γιορτή"
                    )

                else:

                    name = ' '.join(line[1:]).strip()

                    notify(
                        f"{label} {name}'s birthday"
                    )

                bday_flag = True

    if not bday_flag:

        notify(
            f"No birthday or γιορτή for today or up to "
            f"{number_to_word[days_ahead]} days is listed"
        )

name_days = get_today_name_days()

if name_days:
    notify(f" Σήμερα γιορτάζουν τα ονόματα:\n{name_days}")

check_birthday()