# Zenith Agent

A lightweight Python desktop productivity tracker inspired by Hubstaff.

Zenith Agent monitors active application usage, detects distractions, tracks idle time, reminds users to take breaks, and generates productivity logs.

---

## Features

- Real-time active window tracking
- Productivity time logging
- Automatic CSV reports
- Idle detection using keyboard and mouse activity
- Distraction detection
- Desktop notifications
- Overwork reminders
- Final productivity report
- Hotkey controls

---

## Technologies Used

- Python
- PyGetWindow
- Keyboard
- Pynput
- Plyer Notifications
- CSV
- OS Module

---

## How It Works

The application continuously checks the currently active window.

Whenever the active application changes:

- Previous application's time is saved.
- Session duration is logged.
- CSV file is updated.

It also monitors:

- Mouse movement
- Keyboard input
- Inactivity duration

Notifications are triggered whenever:

- User stays idle
- User spends too long on distracting websites
- User works continuously without taking breaks

---

## Hotkeys

| Key | Action |
|------|--------|
| F10 | Start / Pause Tracking |
| ESC | Exit Program |

---

## Productivity Features

### Window Tracking

Tracks active desktop application.

Example:

```
Visual Studio Code
Google Chrome
Spotify
Discord
```

---

### Distraction Detection

Default blacklist:

- YouTube
- Facebook
- Instagram
- Netflix
- Twitter
- Reddit

After 60 seconds of continuous usage, Zenith sends a notification encouraging the user to return to work.

---

### Idle Detection

Using mouse and keyboard listeners, Zenith detects inactivity.

If no movement occurs for 30 seconds:

- Desktop notification appears.

---

### Overwork Reminder

If a user continuously works for more than 30 minutes:

A stretch reminder notification is shown.

---

### CSV Logging

Every application session is stored as:

| Date | Time | Application | Duration |
|------|------|-------------|----------|

---

## Installation

Clone repository

```bash
git clone https://github.com/yourusername/Zenith-Agent.git
```

Move into project

```bash
cd Zenith-Agent
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python main.py
```

---

## Project Architecture

```
Keyboard Listener
        │
Mouse Listener
        │
        ▼
 Activity Detection
        │
        ▼
 Window Tracker
        │
 ├───────────────┐
 ▼               ▼
CSV Logger   Notification Engine
        │
        ▼
 Productivity Report
```

---

## Future Improvements

- GUI Dashboard
- Daily Productivity Graphs
- SQLite Database
- Weekly Analytics
- Focus Mode
- Pomodoro Timer
- Dark Theme
- AI Productivity Suggestions
- System Tray Support
- Cloud Sync

---

## Demo

Example:

![Dashboard](assets/screenshot1.png)

---

## License

MIT License
