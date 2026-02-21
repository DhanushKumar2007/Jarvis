import threading
import yaml
from pynput import keyboard
from ears import record_audio, transcribe_audio
from eyes import capture_and_analyze
from brain import decide_action
from hands import execute_action
from voice import speak

with open("../config.yaml", "r") as f:
    config = yaml.safe_load(f)

is_listening = False
current_keys = set()

def normalize_key(key):
    if hasattr(key, 'vk') and key.vk is not None:
        return key.vk
    if hasattr(key, 'value') and hasattr(key.value, 'vk'):
        return key.value.vk
    return key

def on_press(key):
    global is_listening
    normalized = normalize_key(key)
    current_keys.add(normalized)
    has_ctrl = 162 in current_keys or 163 in current_keys
    has_alt  = 164 in current_keys or 165 in current_keys
    has_j    = 74 in current_keys
    if has_ctrl and has_alt and has_j:
        if not is_listening:
            is_listening = True
            print("[JARVIS] Hotkey detected! Starting...")
            threading.Thread(target=run_jarvis, daemon=True).start()

def on_release(key):
    current_keys.discard(normalize_key(key))

def run_jarvis():
    global is_listening
    try:
        speak("Yes Sir, I am listening.")
        audio_path = record_audio()
        user_text = transcribe_audio(audio_path)
        print(f"[JARVIS] Heard: {user_text}")
        screen_data = capture_and_analyze(user_text)
        action = decide_action(user_text, screen_data)
        execute_action(action)
    except Exception as e:
        print(f"[JARVIS ERROR] {e}")
        speak("I encountered an error, Sir.")
    finally:
        is_listening = False

def main():
    speak("JARVIS online. Ready when you are, Sir.")
    print("[JARVIS] Running. Press Ctrl+Alt+J to activate.")
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()

if __name__ == "__main__":
    main()