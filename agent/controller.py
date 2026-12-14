import logging

from ollama import chat

import config
from tools.registry import NEEDS_CONFIRM, TOOLS

logging.basicConfig(filename="aadesh.log", level=logging.INFO,
                    format="%(asctime)s %(message)s")


def run(text, confirm, dry_run=False):
    """Handle one command. Returns (reply, list of requested calls)."""
    messages = [{"role": "system", "content": config.PROMPT},
                {"role": "user", "content": text}]
    calls, results = [], []
    logging.info("command: %s", text)
    for _ in range(3):  # for example: search, open, reply
        msg = chat(model=config.MODEL, messages=messages,
                   tools=list(TOOLS.values()), think=False,
                   keep_alive="30m").message
        if not msg.tool_calls:
            return msg.content, calls
        messages.append(msg)
        for call in msg.tool_calls:
            name, args = call.function.name, dict(call.function.arguments)
            calls.append((name, args))
            if name not in TOOLS:
                result = "That action is not allowed."
            elif dry_run:  # used by testing: nothing really happens
                result = r"C:\test\result.pdf" if name == "search_files" else "Done."
            elif name in NEEDS_CONFIRM and not confirm(f"{name} {args}?"):
                return "Cancelled.", calls
            else:
                try:
                    result = TOOLS[name](**args)
                except Exception as error:  # report it, never crash
                    result = f"That did not work: {error}"
            logging.info("call: %s %s -> %s", name, args, result)
            messages.append({"role": "tool", "tool_name": name,
                             "content": result})
            results.append(result)
    return results[-1], calls
