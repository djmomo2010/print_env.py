import os

grok = os.environ.get("GROQ_API_KEY")
token = os.environ.get("TELEGRAM_BOT_TOKEN")

print("GROQ_API_KEY len:", len(grok) if grok else None)
print("TELEGRAM_BOT_TOKEN raw:", repr(token))
print("TELEGRAM_BOT_TOKEN len:", len(token) if token else None)
