from agent.controller import run
from voice.recorder import Recorder
from voice.stt import transcribe
from voice.tts import speak

recorder = Recorder()


def confirm(question):
    return input(question + " (y/n) ").strip().lower() == "y"


while True:
    if input("Press Enter to speak (q to quit) ").lower() == "q":
        break
    recorder.start()
    input("Listening. Press Enter to stop ")
    text = transcribe(recorder.stop())
    if not text:
        speak("I did not hear anything.")
        continue
    print("You:", text)
    reply = run(text, confirm)[0]
    print("Aadesh:", reply)
    speak(reply)
