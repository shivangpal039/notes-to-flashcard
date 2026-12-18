import json
import sys

import pytest

from notes_to_flashcard import cli


def test_main_with_text_and_max_cards(monkeypatch, capsys):
    captured = {}

    def fake_generate_deck(notes: str, max_cards: int = 8) -> cli.FlashcardDeck:
        captured["notes"] = notes
        captured["max_cards"] = max_cards
        return cli.FlashcardDeck(
            cards=[cli.Flashcard(question="What is L1?", answer="Lasso penalty.")]
        )

    monkeypatch.setattr(cli, "generate_deck", fake_generate_deck)
    monkeypatch.setattr(
        sys,
        "argv",
        ["notes-to-flashcard", "--text", "Lasso uses L1.", "--max-cards", "3"],
    )

    cli.main()

    assert captured == {"notes": "Lasso uses L1.", "max_cards": 3}
    data = json.loads(capsys.readouterr().out)
    assert data == [{"question": "What is L1?", "answer": "Lasso penalty."}]


def test_main_missing_input_exits_nonzero(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["notes-to-flashcard"])

    with pytest.raises(SystemExit) as exc_info:
        cli.main()

    assert exc_info.value.code != 0


def test_generate_deck_rejects_empty_notes(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with pytest.raises(ValueError, match="empty"):
        cli.generate_deck("   \n  ")


def test_main_file_to_out_json(monkeypatch, tmp_path):
    notes_file = tmp_path / "notes.txt"
    notes_file.write_text("Ridge uses L2.", encoding="utf-8")
    out_file = tmp_path / "cards.json"

    monkeypatch.setattr(
        cli,
        "generate_deck",
        lambda notes, max_cards=8: cli.FlashcardDeck(
            cards=[cli.Flashcard(question="Q?", answer="A.")]
        ),
    )
    monkeypatch.setattr(
        sys,
        "argv",
        ["notes-to-flashcard", str(notes_file), "--out", str(out_file)],
    )

    cli.main()

    assert out_file.exists()
    assert json.loads(out_file.read_text(encoding="utf-8")) == [
        {"question": "Q?", "answer": "A."}
    ]