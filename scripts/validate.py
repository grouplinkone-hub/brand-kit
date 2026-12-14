"""Validação do GL One Knowledge Hub.

Uso:
  python scripts/validate.py                 valida metadados, ids, links e skills
  python scripts/validate.py --index         valida e regenera knowledge/indexes/catalog.json
  python scripts/validate.py --check-index   valida e falha se o catálogo estiver desatualizado (CI)

Só usa a biblioteca padrão do Python.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schemas/document-metadata.schema.json").read_text(encoding="utf-8"))
CATALOG = ROOT / "knowledge/indexes/catalog.json"
DOC_DIRS = ["knowledge", "departments", "governance", "agents/specifications"]
SKIP_PARTS = {".git", "_material", "_template", "node_modules", "public"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

errors = []


def rel(p):
    return p.relative_to(ROOT).as_posix()


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        val = val.strip()
        if val.startswith("[") and val.endswith("]"):
            val = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
        else:
            val = val.strip("'\"")
        meta[key.strip()] = val
    return meta


def check_value(path, key, val, rule):
    if "enum" in rule and val not in rule["enum"]:
        errors.append(f"{path}: '{key}' = '{val}' inválido. Use um de: {', '.join(rule['enum'])}")
    if "pattern" in rule and isinstance(val, str) and not re.search(rule["pattern"], val):
        errors.append(f"{path}: '{key}' = '{val}' fora do formato esperado")
    if "minLength" in rule and isinstance(val, str) and len(val) < rule["minLength"]:
        errors.append(f"{path}: '{key}' muito curto")


def is_doc(p):
    if p.name == "README.md" or SKIP_PARTS & set(p.relative_to(ROOT).parts):
        return False
    return any(rel(p).startswith(d + "/") for d in DOC_DIRS)


def validate_docs():
    docs, ids = [], {}
    for p in sorted(ROOT.rglob("*.md")):
        if not is_doc(p):
            continue
        path = rel(p)
        text = p.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if meta is None:
            errors.append(f"{path}: sem bloco de metadados (--- ... ---) no início")
            continue
        for key in SCHEMA["required"]:
            if key not in meta or meta[key] in ("", []):
                errors.append(f"{path}: falta o campo '{key}'")
        for key, rule in SCHEMA["properties"].items():
            if key not in meta:
                continue
            val = meta[key]
            if rule.get("type") == "array":
                if not isinstance(val, list):
                    errors.append(f"{path}: '{key}' deve ser uma lista, ex.: [all]")
                    continue
                for item in val:
                    check_value(path, key, item, rule["items"])
            else:
                check_value(path, key, val, rule)
        if meta.get("id"):
            if meta["id"] in ids:
                errors.append(f"{path}: id '{meta['id']}' repetido (também em {ids[meta['id']]})")
            ids[meta["id"]] = path
        meta["path"] = path
        meta["placeholders"] = sum(l.count("[PREENCHER]") for l in text.splitlines() if not l.startswith(">"))
        docs.append(meta)
    return docs


def validate_links():
    for p in sorted(ROOT.rglob("*.md")):
        if {".git", "_material", "public"} & set(p.relative_to(ROOT).parts):
            continue
        text = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8"), flags=re.S)
        for target in LINK_RE.findall(text):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            target = target.split("#")[0]
            if target and not (p.parent / target).exists():
                errors.append(f"{rel(p)}: link quebrado -> {target}")


def validate_skills():
    files = (list((ROOT / ".claude/skills").glob("*/SKILL.md")) + list((ROOT / "skills").glob("*/SKILL.md"))
             + list((ROOT / ".claude/agents").glob("*.md")))
    for p in sorted(files):
        meta = parse_frontmatter(p.read_text(encoding="utf-8"))
        if not meta or not meta.get("name") or not meta.get("description"):
            errors.append(f"{rel(p)}: skill/agente precisa de 'name' e 'description' no cabeçalho")


def build_catalog(docs):
    keys = ["id", "title", "type", "classification", "status", "department", "subarea",
            "business_units", "owner", "version", "updated", "path", "placeholders"]
    items = [{k: d.get(k) for k in keys} for d in sorted(docs, key=lambda d: d["path"])]
    return json.dumps({"documents": items}, ensure_ascii=False, indent=2) + "\n"


def main():
    docs = validate_docs()
    validate_links()
    validate_skills()
    catalog = build_catalog(docs)

    if "--index" in sys.argv:
        CATALOG.parent.mkdir(parents=True, exist_ok=True)
        CATALOG.write_text(catalog, encoding="utf-8", newline="\n")
        print(f"Catálogo atualizado: {rel(CATALOG)}")
    elif "--check-index" in sys.argv:
        current = CATALOG.read_text(encoding="utf-8") if CATALOG.exists() else ""
        if current != catalog:
            errors.append(f"{rel(CATALOG)} desatualizado: rode 'python scripts/validate.py --index' e faça commit")

    pend = sum(d["placeholders"] for d in docs)
    print(f"{len(docs)} documentos verificados, {pend} campos [PREENCHER] pendentes.")
    if errors:
        print(f"\n{len(errors)} erro(s):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("Tudo certo.")


if __name__ == "__main__":
    main()
