from reviews import SAM
from tidecrest import MODEL, SYSTEM, client, reply_text

message = client.messages.create(
    model=MODEL,
    max_tokens=1000,
    system=SYSTEM,
    messages=[{"role": "user", "content": "Draft a short reply to this customer review:\n\n" + SAM}],
)

print(reply_text(message))
print(f"\ninput_tokens={message.usage.input_tokens} output_tokens={message.usage.output_tokens}")
