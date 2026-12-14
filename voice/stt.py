from faster_whisper import WhisperModel

model = WhisperModel("base.en", device="cpu", compute_type="int8")


def transcribe(audio):
    if len(audio) == 0:
        return ""
    segments, _ = model.transcribe(audio, language="en", vad_filter=True)
    return " ".join(s.text.strip() for s in segments).strip()
