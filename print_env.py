import os

token = os.environ.get("TELEGRAM_BOT_TOKEN")
grok = os.environ.get("GROQ_API_KEY")

print("TOKEN RAW:", repr(token))
print("TOKEN LEN:", len(token) if token else None)
print("GROQ LEN:", len(grok) if grok else None)
