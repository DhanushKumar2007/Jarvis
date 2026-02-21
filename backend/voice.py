import subprocess
import tempfile
import os
import yaml

with open("../config.yaml", "r") as f:
    config = yaml.safe_load(f)

VOICE_MODEL = config["voice"]["model_path"]
VOICE_CONFIG = config["voice"]["config_path"]

def speak(text: str):
    print(f"[VOICE] Speaking: {text}")
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp.close()
    
    cmd = [
        r".\piper.exe", 
        "--model", VOICE_MODEL,
        "--config", VOICE_CONFIG,
        "--output_file", tmp.name
    ]
    process = subprocess.run(
        cmd,
        input=text.encode(),
        capture_output=True
    )
    
    if process.returncode == 0:
        subprocess.run(["powershell", "-c", f"(New-Object Media.SoundPlayer '{tmp.name}').PlaySync()"])
    else:
        print(f"[VOICE ERROR] {process.stderr.decode()}")
    
    os.unlink(tmp.name)