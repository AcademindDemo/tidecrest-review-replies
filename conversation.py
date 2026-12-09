from reviews import SAM
from tidecrest import draft

turns = [
    "Draft a short reply to this customer review:\n\n" + SAM,
    "Make it shorter and mention a replacement lid.",
    "Now one line for the shop's Instagram reply.",
]
messages = []

for turn in turns:
    print(f"> {turn}\n")
    messages.append({"role": "user", "content": turn})
    message = draft(messages)
    messages.append({"role": "assistant", "content": message.content})
    print(f"\nmessages sent: {len(messages) - 1}, input_tokens={message.usage.input_tokens}\n")
