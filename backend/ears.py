import sounddevice as sd
import numpy as np
import tempfile
import os
import wave
from faster_whisper import WhisperModel

model = WhisperModel("base", device="cpu", compute_type="int8")

def record_audio(duration: int = 5, sample_rate: int = 16000) -> str:
    print("[EARS] Recording...")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
    sd.wait()
    print("[EARS] Done recording.")
    
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    with wave.open(tmp.name, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio.tobytes())
    
    return tmp.name

def transcribe_audio(audio_path: str) -> str:
    segments, _ = model.transcribe(audio_path, beam_size=5)
    text = " ".join([seg.text for seg in segments]).strip()
    os.unlink(audio_path)
    return text