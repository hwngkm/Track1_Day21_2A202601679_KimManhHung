import os
import requests

env = {}
if os.path.exists(".env"):
    for line in open(".env", encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")

# Test OpenAI
o_key = env.get("OPENAI_API_KEY")
if o_key and o_key != "sk-...":
    try:
        r = requests.post("https://api.openai.com/v1/chat/completions",
                          headers={"Authorization": f"Bearer {o_key}"},
                          json={"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "hi"}]},
                          timeout=8)
        print("OpenAI status:", r.status_code, r.text[:150])
    except Exception as e:
        print("OpenAI error:", e)

# Test Gemini
g_key = env.get("GEMINI_API_KEY")
if g_key and g_key != "AQ....":
    for g_model in ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-2.5-flash"]:
        try:
            r = requests.post("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
                              headers={"Authorization": f"Bearer {g_key}"},
                              json={"model": g_model, "messages": [{"role": "user", "content": "hi"}]},
                              timeout=8)
            print(f"Gemini ({g_model}) status:", r.status_code, r.text[:150])
        except Exception as e:
            print(f"Gemini ({g_model}) error:", e)
