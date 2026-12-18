import argparse
import json
import os
import sys
from pathlib import Path

from google import genai
from google.genai import errors, types
from pydantic import BaseModel

DEFAULT_MODEL = "gemini-3.5-flash-lite"
FALLBACK_MODELS = (
    "gemini-3.5-flash-lite",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
)


class Flashcard(BaseModel):
    question: str
    answer: str


class FlashcardDeck(BaseModel):
    cards: list[Flashcard]


def _resolve_candidate_models(requested_model: str | None) -> list[str]:
    candidates: list[str] = []
    for candidate in (
        requested_model,
        os.environ.get("GEMINI_MODEL"),
        DEFAULT_MODEL,
        *FALLBACK_MODELS,
    ):
        if candidate:
            cleaned = candidate.strip()
            if cleaned.startswith("models/"):
                cleaned = cleaned.removeprefix("models/")
            if cleaned and cleaned not in candidates:
                candidates.append(cleaned)
    return candidates


def generate_deck(
    notes: str,
    max_cards: int = 8,
    model: str | None = None,
) -> FlashcardDeck:
    if not notes or not notes.strip():
        raise ValueError("Notes text cannot be empty.")
    if max_cards < 1:
        raise ValueError("--max-cards must be at least 1.")

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Set GEMINI_API_KEY in your environment first.")

    client = genai.Client(api_key=api_key)
    prompt = (
        f"Create up to {max_cards} concise Q&A flashcards from these notes. "
        "Stick strictly to facts present in the notes.\n\n"
        f"NOTES:\n{notes}"
    )

    config = types.GenerateContentConfig(
        temperature=0.2,
        response_mime_type="application/json",
        response_schema=FlashcardDeck,
    )

    candidates = _resolve_candidate_models(model)
    last_not_found: errors.APIError | None = None

    for candidate in candidates:
        try:
            response = client.models.generate_content(
                model=candidate,
                contents=prompt,
                config=config,
            )
        except errors.APIError as exc:
            if exc.code == 404:
                last_not_found = exc
                continue
            raise RuntimeError(f"Gemini API error ({exc.code}): {exc.message}") from exc

        if not response.text:
            raise RuntimeError(f"Model '{candidate}' returned an empty response.")

        try:
            return FlashcardDeck.model_validate_json(response.text)
        except ValueError as exc:
            raise RuntimeError(f"Invalid JSON from model '{candidate}': {exc}") from exc

    detail = last_not_found.message if last_not_found else "No supported model found."
    raise RuntimeError(
        f"None of the candidate Gemini models worked ({', '.join(candidates)}). "
        f"Set --model or GEMINI_MODEL. Last error: {detail}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate flashcards from notes.")
    parser.add_argument("file", nargs="?", help="Path to a .txt notes file")
    parser.add_argument("--text", help="Inline notes text")
    parser.add_argument("--max-cards", type=int, default=8)
    parser.add_argument(
        "--model",
        default=None,
        help=f"Gemini model name (defaults to GEMINI_MODEL or {DEFAULT_MODEL})",
    )
    parser.add_argument("--out", help="Optional output JSON path")
    args = parser.parse_args()

    if args.file:
        file_path = Path(args.file)
        if not file_path.is_file():
            parser.exit(status=1, message=f"Error: File not found: {file_path}\n")
        notes = file_path.read_text(encoding="utf-8")
    elif args.text:
        notes = args.text
    else:
        parser.error("Provide a .txt file path or --text")

    try:
        deck = generate_deck(notes, max_cards=args.max_cards, model=args.model)
    except (ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc

    payload = json.dumps([c.model_dump() for c in deck.cards], indent=2)

    if args.out:
        out_path = Path(args.out)
        if out_path.parent and not out_path.parent.exists():
            out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
        print(f"Saved {len(deck.cards)} cards to {out_path}")
    else:
        print(payload)


if __name__ == "__main__":
    main()