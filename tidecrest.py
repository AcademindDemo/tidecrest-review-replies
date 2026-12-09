import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"
SYSTEM = "You write replies to customer reviews for Pebblecraft, a small mug shop. Be warm and brief, at most three sentences."


def reply_text(message):
    return "".join(block.text for block in message.content if block.type == "text")
