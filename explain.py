import os, sys, requests

report = open(sys.argv[1]).read()
url = f"https://generativelanguage.googleapis.com/v1beta/models/{os.environ['GEMINI_MODEL']}:generateContent"
prompt = "Explain this backup report in 3 simple lines and suggest one action:\n" + report

r = requests.post(url, headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
                  json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=30)
r.raise_for_status()
print(r.json()["candidates"][0]["content"]["parts"][0]["text"])
