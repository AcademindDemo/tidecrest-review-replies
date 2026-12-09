# Tidecrest review replies

Tidecrest (`tidecrestreviews.com`) drafts replies to customer reviews for small shops. This is its reply service for Pebblecraft, a small mug shop: a small Python backend that sends a review to Claude through the Messages API and gets back a warm, short reply in the shop's tone.

This is a demo for Academind's Claude Certified Developer course. It's written in Python, but the concepts are the same in any language Anthropic's SDKs serve: the system prompt, the conversation your code resends, the stop reason, streaming, and images and PDFs as content blocks.

## Run it

You need [uv](https://docs.astral.sh/uv/) and an Anthropic API key. The key comes only from the environment, never from the code:

```sh
export ANTHROPIC_API_KEY="your-api-key"
uv run main.py
```

Or put `ANTHROPIC_API_KEY=...` in a `.env` file next to this README; `.gitignore` keeps it out of the repository.

| Script | What it does |
| --- | --- |
| `uv run main.py` | Drafts a reply to Sam's review of the travel lid whose hinge snapped |
| `uv run main.py 60` | The same with `max_tokens` set to 60, so the reply is cut off and sent again |
| `uv run conversation.py` | Asks for a shorter version, then a one-line Instagram reply, resending the whole conversation each turn |
| `uv run photo_review.py` | Drafts a reply to a review with a photo of a cracked mug, sending the photo and Pebblecraft's warranty PDF along |
| `uv run photo_review.py --url` | The same, with the photo and PDF sent as URLs to this repository's `assets/` |

Every request uses `claude-haiku-5-5`. Each run costs a fraction of a cent.

## The steps

Each step of the lecture is a tag: `step-0-before`, `step-1-client`, `step-2-history`, `step-3-stop`, `step-4-stream` and `step-5-attachments`. The last is also `build-review-replies`.

The reviews, the photo and the warranty are made up for the course.
