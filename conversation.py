from reviews import SAM
from tidecrest import MODEL, SYSTEM, client, reply_text

turns = [
    "Draft a short reply to this customer review:\n\n" + SAM,
    "Make it shorter and mention a replacement lid.",
    "Now one line for the shop's Instagram reply.",
]
messages = []

for turn in turns:
    messages.append({"role": "user", "content": turn})
    message = client.messages.create(model=MODEL, max_tokens=1000, system=SYSTEM, messages=messages)
    messages.append({"role": "assistant", "content": message.content})

    print(f"> {turn}\n")
    print(reply_text(message))
    print(f"\nmessages sent: {len(messages) - 1}, input_tokens={message.usage.input_tokens}\n")
