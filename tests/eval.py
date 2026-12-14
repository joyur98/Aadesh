import json
import sys
import time

from agent.controller import run

path = sys.argv[1] if len(sys.argv) > 1 else "tests/commands_dev.json"
with open(path, encoding="utf-8") as file:
    cases = json.load(file)

right_tool = right_args = 0
times = []
for case in cases:
    start = time.time()
    _, calls = run(case["say"], confirm=lambda q: False, dry_run=True)
    times.append(time.time() - start)
    name, args = calls[0] if calls else (None, {})
    tool_ok = name == case["tool"]
    args_ok = tool_ok and all(
        value.lower() in str(args.get(key, "")).lower()
        for key, value in case["args"].items())
    right_tool += tool_ok
    right_args += args_ok
    if not args_ok:
        print("FAIL:", case["say"], "->", name, args)

print(f"Function: {right_tool}/{len(cases)}  Arguments: {right_args}/{len(cases)}")
print(f"Median time: {sorted(times)[len(times) // 2]:.1f} s")
