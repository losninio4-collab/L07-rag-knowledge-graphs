"""Run one prompt in a fresh headless Claude session (= /clear) and measure context tokens.

before = context size of the first model request (system prompt + tools + skills + prompt)
after  = context size of the last model request + its output (what /context would show at the end)
"""
import json
import subprocess
import sys
from pathlib import Path

name, prompt_file = sys.argv[1], sys.argv[2]
prompt = Path(prompt_file).read_text(encoding="utf-8")
import shutil
claude_exe = shutil.which("claude") or shutil.which("claude.cmd") or shutil.which("claude.exe")
cmd = [claude_exe, "-p", "--output-format", "stream-json", "--verbose",
       "--allowedTools", "Bash,PowerShell,Read,Glob,Grep"]
proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8")
Path(f"logs/run_{name}.jsonl").write_text(proc.stdout, encoding="utf-8")

ctx, result, final_usage = [], None, None
for line in proc.stdout.splitlines():
    try:
        ev = json.loads(line)
    except json.JSONDecodeError:
        continue
    if ev.get("type") == "assistant":
        u = ev["message"].get("usage", {})
        size = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) \
            + u.get("cache_creation_input_tokens", 0)
        mid = ev["message"].get("id")
        if not ctx or ctx[-1][0] != mid:
            ctx.append([mid, size, u.get("output_tokens", 0)])
        else:
            ctx[-1][2] = max(ctx[-1][2], u.get("output_tokens", 0))
    if ev.get("type") == "result":
        result, final_usage = ev.get("result"), ev

before = ctx[0][1]
after = ctx[-1][1] + ctx[-1][2]
out = {"name": name, "before": before, "after": after, "diff": after - before,
       "requests": len(ctx), "cost_usd": final_usage.get("total_cost_usd"),
       "answer": result}
Path(f"logs/run_{name}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=2))
