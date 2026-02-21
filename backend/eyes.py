import base64
import json
import re
import ollama
from PIL import ImageGrab, Image
from io import BytesIO

def capture_screenshot() -> str:
    screenshot = ImageGrab.grab()
    screenshot = screenshot.resize((1280, 720), Image.LANCZOS)
    buffer = BytesIO()
    screenshot.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

def capture_and_analyze(user_text: str) -> dict:
    screenshot_b64 = capture_screenshot()
    
    prompt = f"""Analyze this screenshot. The user wants to: '{user_text}'
If there is a UI element to interact with, return JSON only:
{{"coordinates": {{"x": 0, "y": 0}}, "action_type": "click", "element": "description"}}
If it's just a question with no click needed:
{{"coordinates": null, "action_type": "speak", "element": null}}
Return only JSON, no other text."""

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[{
            "role": "user",
            "content": prompt,
            "images": [screenshot_b64]
        }]
    )
    
    raw = response['message']['content'].strip()
    
    try:
        match = re.search(r'\{.*\}', raw, re.DOTALL)
        if match:
            return json.loads(match.group())
    except json.JSONDecodeError:
        pass
    
    return {"coordinates": None, "action_type": "speak", "element": None}