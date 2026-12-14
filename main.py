from agent.controller import run


def confirm(question):
    return input(question + " (y/n) ").strip().lower() == "y"


while True:
    text = input("You: ").strip()
    if text.lower() in ("exit", "quit"):
        break
    if text:
        print("Aadesh:", run(text, confirm)[0])
