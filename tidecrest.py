import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"
SYSTEM = "You write replies to customer reviews for Pebblecraft, a small mug shop. Be warm and brief, at most three sentences."


class NotPosted(Exception):
    pass


def reply_text(message):
    return "".join(block.text for block in message.content if block.type == "text")


def draft(messages, max_tokens=1000):
    message = client.messages.create(model=MODEL, max_tokens=max_tokens, system=SYSTEM, messages=messages)
    match message.stop_reason:
        case "end_turn":
            return message
        case "max_tokens":
            print(f"[max_tokens] cut off at {max_tokens} tokens: {reply_text(message)!r}")
            print(f"[max_tokens] not posted, sending again with max_tokens={max_tokens * 4}\n")
            return draft(messages, max_tokens * 4)
        case "refusal":
            raise NotPosted("refusal: Claude declined to write this reply")
        case "stop_sequence":
            raise NotPosted("stop_sequence: this service sets no stop sequences")
        case "tool_use" | "pause_turn":
            raise NotPosted(f"{message.stop_reason}: this service gives Claude no tools")
        case "model_context_window_exceeded":
            raise NotPosted("model_context_window_exceeded: the conversation no longer fits the context window")
