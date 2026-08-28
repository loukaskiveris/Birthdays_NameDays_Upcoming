# Birthday & Name Day Reminder

A simple Python script that automatically checks upcoming birthdays and today's Greek name days, then sends notifications to a phone via **ntfy**.

## Features

* 🎂 Checks birthdays for today and the next 5 days.
* 🎉 Retrieves today's Greek name days from eortologio.net.
* 📱 Sends notifications to a mobile phone using ntfy.
* 🖥️ Prints debug information to the console.
* 📄 Uses a simple `Birthdays.txt` file for storing birthdays.
* 📁 Uses a relative path, so the script and `Birthdays.txt` can be kept in the same directory.
* ⏰ Designed to run automatically once per day using Windows Task Scheduler.
* 🇬🇷 Supports Greek and English names using UTF-8 encoding.

## Birthdays.txt Format

Each birthday is stored using the following format:

```text
26/08 John Johnies
01/09 Kostas Kostiou
08/09 Loukas Loukiou
23/09 George Georgiou
```
Yes you are funny and I have only Cypriot friends 😑

The year is not required because the script only checks the day and month.

## Requirements

Python 3 and the `requests` package:

```bash
pip install requests
```

## Notifications

The script sends notifications through:

**ntfy**

The ntfy topic is configured directly in the Python script:

```python
NTFY_TOPIC = "your_topic"
```

Subscribe to the same topic using the ntfy mobile application to receive the notifications on your phone.

## Automatic Execution

For automatic daily execution on Windows, configure the script in **Windows Task Scheduler**.

Example:

```text
Trigger: Daily
Action: python BirthdayScriptUpcoming.py
```

The task can also be configured to run as soon as possible if a scheduled execution was missed.

## Example

A typical notification might look like:

```text
🎉 Σήμερα γιορτάζουν:
Δάμων
```

and, if a birthday is coming up:

```text
🎂 In four days is Loukas Loukiou's birthday
```

The script is intended as a lightweight personal reminder without requiring a dedicated server or database.
