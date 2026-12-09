import sys

from reviews import SAM
from tidecrest import draft, reply_text

max_tokens = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
message = draft([{"role": "user", "content": "Draft a short reply to this customer review:\n\n" + SAM}], max_tokens)

print(reply_text(message))
print(f"\nstop_reason={message.stop_reason} input_tokens={message.usage.input_tokens} output_tokens={message.usage.output_tokens}")
