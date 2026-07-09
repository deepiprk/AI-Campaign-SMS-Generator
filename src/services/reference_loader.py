from pathlib import Path


def load_card_references():
    file_path = Path("src/data/card_reference_templates.txt")
    return file_path.read_text(encoding="utf-8")