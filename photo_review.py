import base64
import sys
from pathlib import Path

from reviews import CRACKED
from tidecrest import draft

ASSETS_URL = "https://raw.githubusercontent.com/AcademindDemo/tidecrest-review-replies/main/assets"


def source(name, media_type):
    if "--url" in sys.argv:
        return {"type": "url", "url": f"{ASSETS_URL}/{name}"}
    data = base64.standard_b64encode(Path("assets", name).read_bytes()).decode()
    return {"type": "base64", "media_type": media_type, "data": data}


message = draft([{
    "role": "user",
    "content": [
        {"type": "image", "source": source("broken-mug.jpg", "image/jpeg")},
        {"type": "document", "source": source("warranty.pdf", "application/pdf")},
        {"type": "text", "text": "Draft a short reply to this customer review. Say what the customer's photo shows and what Pebblecraft's warranty, the PDF, offers.\n\n" + CRACKED},
    ],
}])

print(f"\nstop_reason={message.stop_reason} input_tokens={message.usage.input_tokens} output_tokens={message.usage.output_tokens}")
