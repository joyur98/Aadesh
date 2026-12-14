import io
import wave
import winsound

from piper_tts import PiperVoice

voice = PiperVoice.load("voices/en_US-lessac-medium.onnx")


def speak(text):
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        voice.synthesize_wav(text, wav)
    winsound.PlaySound(buffer.getvalue(), winsound.SND_MEMORY)
