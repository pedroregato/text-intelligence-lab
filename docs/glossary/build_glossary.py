"""Generate TIL glossary views from canonical glossary sources.

Requires:
    pip install pyyaml

Usage:
    python docs/glossary/build_glossary.py

The main source is glossary.yaml. Small curricular additions may live in
`glossary.extensions.yaml`; the generator merges them and rejects duplicate IDs.
"""
from pathlib import Path
import json
import re
import unicodedata

import yaml

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "glossary.yaml"
EXTENSIONS = ROOT / "glossary.extensions.yaml"
WEB = ROOT / "web"

CATEGORY_NAMES = {
    "core": {"pt-BR": "Conceitos fundamentais", "en": "Core concepts"},
    "text-intelligence": {"pt-BR": "Text Intelligence", "en": "Text Intelligence"},
    "engineering": {"pt-BR": "Experimentação e engenharia", "en": "Experimentation and engineering"},
    "machine-learning": {"pt-BR": "Machine Learning e estatística", "en": "Machine Learning and statistics"},
    "evaluation": {"pt-BR": "Avaliação", "en": "Evaluation"},
    "production": {"pt-BR": "Produção e operação", "en": "Production and operations"},
}


def load_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def load_data():
    data = load_yaml(SOURCE)
    data.setdefault("terms", [])

    if EXTENSIONS.exists():
        extension_data = load_yaml(EXTENSIONS)
        extension_terms = extension_data.get("terms", [])

        existing_ids = {item["id"] for item in data["terms"]}
        duplicate_ids = sorted(
            item["id"] for item in extension_terms if item["id"] in existing_ids
        )
        if duplicate_ids:
            raise ValueError(
                "Duplicate glossary term IDs found in extensions: "
                + ", ".join(duplicate_ids)
            )

        data["terms"].extend(extension_terms)

    ids = [item["id"] for item in data["terms"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Glossary contains duplicate term IDs.")

    unknown_categories = sorted(
        {item["category"] for item in data["terms"]}
        - set(CATEGORY_NAMES)
    )
    if unknown_categories:
        raise ValueError(
            "Unknown glossary categories: " + ", ".join(unknown_categories)
        )

    return data


REPO_URL = "https://github.com/pedroregato/text-intelligence-lab/blob/main/"
NAVIGATION = ROOT.parent.parent / "course" / "navigation.json"


def load_lessons():
    """Map lesson id -> {title, path, url} from course/navigation.json."""
    if not NAVIGATION.exists():
        return {}
    nav = json.loads(NAVIGATION.read_text(encoding="utf-8"))
    return {item["id"]: item for item in nav.get("lessons", [])}


def sort_key(text):
    """Accent- and case-insensitive key for alphabetical order."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c)).casefold()


def anchor(text):
    """GitHub-style heading anchor."""
    slug = text.strip().lower()
    slug = re.sub(r"[^\w\- ]", "", slug, flags=re.UNICODE)
    return slug.replace(" ", "-")


def lesson_label(lesson_id, lang):
    return ("Aula " if lang == "pt-BR" else "Lesson ") + lesson_id


def markdown(data, lang, lessons):
    title = "# Glossário Vivo do TIL — PT-BR" if lang == "pt-BR" else "# TIL Living Glossary — EN"
    note = (
        "> Gerado a partir de `glossary.yaml` + extensões curriculares. Não edite manualmente como fonte primária."
        if lang == "pt-BR"
        else "> Generated from `glossary.yaml` + curriculum extensions. Do not edit manually as the primary source."
    )
    search_note = (
        "> Busca interativa: abra [web/index.html](web/index.html) no navegador (busca ao digitar, sem acento, por aula e por origem)."
        if lang == "pt-BR"
        else "> Interactive search: open [web/index.html](web/index.html) in a browser (search as you type, accent-insensitive, by lesson and source)."
    )
    terms = sorted(data["terms"], key=lambda item: sort_key(item[lang]["term"]))
    lines = [title, "", note, "", search_note, ""]

    # Alphabetical index grouped by first letter.
    lines.extend(["## " + ("Índice" if lang == "pt-BR" else "Index"), ""])
    groups = {}
    for item in terms:
        letter = sort_key(item[lang]["term"])[:1].upper() or "#"
        groups.setdefault(letter, []).append(item)
    for letter in sorted(groups):
        links = " · ".join(
            f"[{x[lang]['term']}](#{anchor(x[lang]['term'])})" for x in groups[letter]
        )
        lines.extend([f"**{letter}** — {links}", ""])
    lines.extend(["---", ""])

    for item in terms:
        x = item[lang]
        lines.extend([f"## {x['term']}", ""])
        if lang == "pt-BR":
            lines.extend([f"**English:** {x.get('english_term', item['en']['term'])}", ""])
        lesson_id = str(item["lesson_first_seen"])
        lesson = lessons.get(lesson_id)
        lesson_text = lesson_id
        if lesson:
            lesson_text = f"[{lesson_id}](../../{lesson['path']})"
        lines.extend([
            x["definition"], "",
            f"**{'No TIL' if lang == 'pt-BR' else 'In TIL'}:** {x['til_context']}", "",
            f"**{'Exemplo' if lang == 'pt-BR' else 'Example'}:** {x['example']}", "",
            f"**{'Primeira aula' if lang == 'pt-BR' else 'First lesson'}:** {lesson_text}", "",
        ])
        if item.get("appears_in"):
            label = "Aparece em" if lang == "pt-BR" else "Appears in"
            lines.extend([f"**{label}:** {', '.join(item['appears_in'])}", ""])
    return "\n".join(lines)


def html_page(data, lessons):
    terms = sorted(data["terms"], key=lambda item: sort_key(item["pt-BR"]["term"]))
    payload = json.dumps(terms, ensure_ascii=False)
    categories = json.dumps(CATEGORY_NAMES, ensure_ascii=False)
    lesson_payload = json.dumps(
        {
            lid: {"title": item["title"], "github": REPO_URL + item["path"], "kaggle": item.get("url", "")}
            for lid, item in lessons.items()
        },
        ensure_ascii=False,
    )
    template = (ROOT / "web_template.html").read_text(encoding="utf-8")
    return (
        template.replace("__TERMS__", payload)
        .replace("__CATEGORIES__", categories)
        .replace("__LESSONS__", lesson_payload)
    )


def main():
    data = load_data()
    lessons = load_lessons()
    unknown_lessons = sorted(
        {str(item["lesson_first_seen"]) for item in data["terms"]} - set(lessons)
    )
    if lessons and unknown_lessons:
        raise ValueError("Unknown lesson ids in glossary: " + ", ".join(unknown_lessons))
    (ROOT / "glossary.pt-BR.md").write_text(markdown(data, "pt-BR", lessons), encoding="utf-8")
    (ROOT / "glossary.en.md").write_text(markdown(data, "en", lessons), encoding="utf-8")
    WEB.mkdir(exist_ok=True)
    (WEB / "index.html").write_text(html_page(data, lessons), encoding="utf-8")
    print("Generated glossary.pt-BR.md, glossary.en.md and web/index.html")


if __name__ == "__main__":
    main()
