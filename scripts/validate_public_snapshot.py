from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "retinal_oct_classification_xai_colab.ipynb"
THESIS_PDF = ROOT / "thesis" / "Daniele_Ippolito_Tesi_Finale.pdf"
EXPECTED_THESIS_SHA256 = "75073dcbfe0bf5bc9af279bf656911f2a2add8022687d309b93b5ffd4de699bb"

TEXT_SUFFIXES = {
    ".ipynb",
    ".md",
    ".py",
    ".txt",
    ".yml",
    ".yaml",
    ".toml",
    ".cfg",
    ".ini",
}

BANNED_BINARY_SUFFIXES = {
    ".zip",
    ".7z",
    ".rar",
    ".tar",
    ".gz",
    ".pt",
    ".pth",
    ".ckpt",
    ".safetensors",
    ".onnx",
    ".png",
    ".jpg",
    ".jpeg",
    ".bmp",
    ".tif",
    ".tiff",
}

PRIVATE_MARKERS = [
    "C:" + "\\Users" + "\\Utente",
    "Desktop" + "\\Tesi",
    "early" + " DME",
    "Oct" + " sani",
    "severe_advanced" + " DME",
    "ZhangLab" + "Data",
]

SECRET_PATTERNS = {
    "OpenAI API key": re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    "GitHub token": re.compile(r"(?:ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{20,}"),
    "Hugging Face token": re.compile(r"hf_[A-Za-z0-9]{20,}"),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_-]{20,}"),
    "AWS access key": re.compile(r"AKIA[0-9A-Z]{16}"),
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_repo_files() -> list[Path]:
    return sorted(
        p
        for p in ROOT.rglob("*")
        if p.is_file() and ".git" not in p.parts
    )


def validate_file_inventory() -> None:
    for path in iter_repo_files():
        if path.suffix.lower() in BANNED_BINARY_SUFFIXES:
            fail(f"non-redistributable/raw-looking file present: {path.relative_to(ROOT)}")


def validate_notebook() -> None:
    if not NOTEBOOK.exists():
        fail(f"missing notebook: {NOTEBOOK.relative_to(ROOT)}")

    nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    for idx, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue
        if cell.get("outputs"):
            fail(f"notebook code cell {idx} still contains outputs")
        if cell.get("execution_count") is not None:
            fail(f"notebook code cell {idx} still contains an execution_count")


def validate_thesis_pdf() -> None:
    if not THESIS_PDF.exists():
        fail(f"missing thesis PDF: {THESIS_PDF.relative_to(ROOT)}")
    actual = sha256(THESIS_PDF)
    if actual != EXPECTED_THESIS_SHA256:
        fail(
            "thesis PDF hash changed; rerun the privacy/licensing review "
            f"before publishing. expected={EXPECTED_THESIS_SHA256} actual={actual}"
        )


def validate_text_content() -> None:
    for path in iter_repo_files():
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(ROOT)
        for marker in PRIVATE_MARKERS:
            if marker.lower() in text.lower():
                fail(f"private marker {marker!r} found in {rel}")
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                fail(f"{label} pattern found in {rel}")


def main() -> None:
    validate_file_inventory()
    validate_notebook()
    validate_thesis_pdf()
    validate_text_content()
    print("Public snapshot validation passed.")


if __name__ == "__main__":
    main()
