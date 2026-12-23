import json
import urllib.request
import urllib.error

try: 
    with open("sample.log") as f:
        text = f.read()
except FileNotFoundError:
    print("Could not find sample.log. Make sure you're in the right folder.")
    raise SystemExit
data = json.dumps({
    "model": "qwen/qwen3.5-9b",
    "messages": [
        {"role": "user", "content": "Briefly summarize these firewall logs and flag anything suspicious:\n" + text}
    ]
}).encode("utf-8")

req = urllib.request.Request(
    "http://127.0.0.1:1234/v1/chat/completions",
    data=data,
    headers={"Content-Type": "application/json"}
)

try:
    with urllib.request.urlopen(req, timeout=60) as resp:
        result = json.loads(resp.read().decode("utf-8"))
except urllib.error.URLError:
    print("Could not reach LM Studio at 127.0.0.1:1234. Make sure the local server is running.")
    raise SystemExit
    result = json.loads(resp.read().decode("utf-8"))

print(result["choices"][0]["message"]["content"])
