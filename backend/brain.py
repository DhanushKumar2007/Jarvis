KEYWORDS = {
    "instagram":      {"action_type": "launch",      "app": "instagram", "reply": "Opening Instagram, Sir."},
    "chrome":         {"action_type": "launch",       "app": "chrome",    "reply": "Opening Chrome, Sir."},
    "google":         {"action_type": "launch",       "app": "chrome",    "reply": "Opening Chrome, Sir."},
    "youtube":        {"action_type": "launch",       "app": "chrome",    "reply": "Opening YouTube, Sir.", "url": "https://www.youtube.com"},
    "notepad":        {"action_type": "launch",       "app": "notepad",   "reply": "Opening Notepad, Sir."},
    "calculator":     {"action_type": "launch",       "app": "calc",      "reply": "Opening Calculator, Sir."},
    "scroll down":    {"action_type": "scroll",       "direction": -15,   "reply": "Scrolling down, Sir."},
    "scroll up":      {"action_type": "scroll",       "direction": 15,    "reply": "Scrolling up, Sir."},
    "scrolling down": {"action_type": "scroll",       "direction": -15,   "reply": "Scrolling down, Sir."},
    "scrolling up":   {"action_type": "scroll",       "direction": 15,    "reply": "Scrolling up, Sir."},
    "start scroll":   {"action_type": "scroll",       "direction": -15,   "reply": "Scrolling down, Sir."},
    "keep scroll":    {"action_type": "scroll",       "direction": -15,   "reply": "Scrolling down, Sir."},
    "scrolling":      {"action_type": "scroll",       "direction": -15,   "reply": "Scrolling down, Sir."},
    "like":           {"action_type": "like",                             "reply": "Liking that post, Sir."},
    "stop":           {"action_type": "stop_scroll",                      "reply": "Stopped, Sir."},
    "pause":          {"action_type": "stop_scroll",                      "reply": "Stopped, Sir."},
    "enough":         {"action_type": "stop_scroll",                      "reply": "Stopped, Sir."},
    "cancel":         {"action_type": "stop_scroll",                      "reply": "Stopped, Sir."},
    "close":          {"action_type": "hotkey",       "keys": ["alt","f4"], "reply": "Closing, Sir."},
    "minimize":       {"action_type": "hotkey",       "keys": ["win","down"], "reply": "Minimizing, Sir."},
    "new tab":        {"action_type": "hotkey",       "keys": ["ctrl","t"], "reply": "New tab, Sir."},
}

def decide_action(user_text: str, screen_data: dict) -> dict:
    text = user_text.lower()

    stop_words = ["stop", "pause", "enough", "cancel", "halt", "quit scrolling", "that's enough", "thats enough"]
    for word in stop_words:
        if word in text:
            print(f"[BRAIN] Stop matched: '{word}'")
            return {"action_type": "stop_scroll", "reply": "Stopped, Sir."}

    for keyword, action in KEYWORDS.items():
        if keyword in text:
            print(f"[BRAIN] Matched: '{keyword}'")
            return action

    return {"action_type": "speak", "reply": "I didn't catch that, Sir. Please try again."}