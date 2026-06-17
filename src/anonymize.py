"""M2-B2 — Fonction d'anonymisation à compléter (phase async individuelle).

Tu choisis ta stratégie et tu la défends dans `reflexion.md` :
- Suppression : remplacer l'entité par `[REDACTED]` ou `[NAME]`
- Substitution : Faker côté apprenant, ré-injection
- Généralisation : remplacer par un rôle (`[MANAGER]`, `[EMPLOYEE]`)
- Hash : empreinte irréversible

Le squelette pose la signature minimale. À toi de remplir.
"""
from __future__ import annotations

import hashlib
import re

try:
    import spacy
except Exception:  # pragma: no cover - keeps script usable without spaCy installed
    spacy = None

NLP = None
if spacy is not None:
    for model_name in ("en_core_web_md", "fr_core_news_md"):
        try:
            NLP = spacy.load(model_name)
            break
        except Exception:
            continue

# Regex de complément (spaCy ne couvre pas tout — email, IBAN partiel, téléphone US)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
PHONE_RE = re.compile(r"\b\d{3}[.-]?\d{3}[.-]?\d{4}\b")
IBAN_PARTIAL_RE = re.compile(r"\*{2,}\d{4}")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
TICKET_RE = re.compile(r"\bHR-\d{4,}\b")

SALT = "m2-b2-theo"


def _hash_token(token: str, n: int = 10) -> str:
    digest = hashlib.sha256(f"{SALT}:{token}".encode("utf-8")).hexdigest()[:n]
    return f"[HASH_{digest}]"


def _replace_spans(text: str, spans: list[tuple[int, int, str]]) -> str:
    if not spans:
        return text

    chunks: list[str] = []
    cursor = 0
    for start, end, repl in sorted(spans, key=lambda x: x[0]):
        if start < cursor:
            continue
        chunks.append(text[cursor:start])
        chunks.append(repl)
        cursor = end
    chunks.append(text[cursor:])
    return "".join(chunks)


def anonymize_comments(text: str) -> str:
    """Anonymise un commentaire manager.

    Args:
        text: Texte libre potentiellement contenant des PII.

    Returns:
        Texte anonymisé selon la stratégie choisie.
    """
    if not isinstance(text, str):
        text = str(text)

    # 1) Suppression pattern-based (deterministic PII)
    text = DATE_RE.sub("[DATE]", text)
    text = EMAIL_RE.sub("[EMAIL]", text)
    text = PHONE_RE.sub("[PHONE]", text)
    text = IBAN_PARTIAL_RE.sub("[IBAN]", text)
    text = TICKET_RE.sub(lambda m: _hash_token(m.group(0)), text)

    # 2) NER-based masking for semantic entities
    if NLP is None:
        return text

    doc = NLP(text)
    spans: list[tuple[int, int, str]] = []

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            spans.append((ent.start_char, ent.end_char, "[NAME]"))
        elif ent.label_ == "ORG":
            spans.append((ent.start_char, ent.end_char, "[ORG]"))
        elif ent.label_ == "GPE":
            spans.append((ent.start_char, ent.end_char, "[LOCATION]"))

    return _replace_spans(text, spans)


if __name__ == "__main__":
    # Test rapide
    sample = (
        "Allison Hill is a strong promotion candidate this year. "
        "Discussed with HR (Rhonda Smith, 651.216.1559). "
        "Budget pre-approved on account ****3503."
    )
    print("Avant :", sample)
    print("Après :", anonymize_comments(sample))