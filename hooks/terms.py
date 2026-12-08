"""mkdocs hook: anchors for the terms on the terms page.

docs/terms/index.md is the source of the profile's terms
(scripts/profile_tool.py): each row of a table with the columns
Term | Kind | Description | Mappings | Status is a term, whose IRI is
<base>terms#<Term>. This hook gives each such row the anchor its IRI ends in,
and links the terms named in the Status column ("replaced by `LabNote`").

A table with the SKOS columns after Status (Label, Notation, Broader,
Editorial note; see "Terms as a SKOS concept scheme" in DEVELOPMENT.md) is
shown as text instead: each term is a heading with the anchor its IRI ends
in, one level below the section it is in, and one more for each broader
term in the page, followed by its IRI and links to its broader and narrower
terms, its description as a paragraph, and its editorial note.
"""
import re

COLUMNS = ["term", "kind", "description", "mappings", "status"]
SKOS = ["label", "notation", "broader", "editorial note"]


def _cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def _name(cell):
    return cell.replace("`", "").strip()


def _tables(lines):
    """(start, end, header, rows) of each terms table; rows are dicts by lower-case header."""
    n = 0
    while n < len(lines):
        if not lines[n].startswith("|"):
            n += 1
            continue
        start, header = n, [c.lower() for c in _cells(lines[n])]
        rows = []
        n += 1
        while n < len(lines) and lines[n].startswith("|"):
            row = _cells(lines[n])
            if not all(re.fullmatch(r":?-+:?", c) for c in row):
                rows.append(dict(zip(header, row + [""] * (len(header) - len(row)))))
            n += 1
        if header[:len(COLUMNS)] == COLUMNS:
            yield start, n, header, rows


def _link_replaced(status):
    return re.sub(r"(replaced by\s+)`([A-Za-z_][\w.-]*)`", r"\1[`\2`](#\2)", status)


def _as_text(rows, terms, level, base):
    """The Markdown of a SKOS terms table, as headings and paragraphs."""
    out = []
    for row in rows:
        name = _name(row["term"])
        term = terms[name]
        depth, broader = 0, term["broader"]
        while broader and broader[0] in terms and depth < 6:
            depth += 1
            broader = terms[broader[0]]["broader"]
        heading = " ".join(x for x in (term["notation"], term["label"] or name) if x)
        out += [f"{'#' * min(level + 1 + depth, 6)} {heading} {{ #{name} }}", ""]
        facts = [f"`{base}terms#{name}`" if base else f"`{name}`"]
        if term["broader"]:
            facts.append("in " + ", ".join(f"[{terms[b]['title'] if b in terms else b}](#{b})"
                                           for b in term["broader"]))
        narrower = [n for n, t in terms.items() if name in t["broader"]]
        if narrower:
            facts.append("includes " + ", ".join(f"[{terms[n]['title']}](#{n})" for n in narrower))
        out += [" · ".join(facts), ""]
        if row["mappings"]:
            out += [f"Mappings: {row['mappings']}", ""]
        if row["status"]:
            out += ['!!! warning "Deprecated"', f"    {_link_replaced(row['status'])}", ""]
        out += [row["description"], ""]
        if row.get("editorial note"):
            out += ['!!! note "Editorial note"', f"    {row['editorial note']}", ""]
    return out


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != "terms/index.md":
        return markdown
    lines = markdown.splitlines()
    tables = list(_tables(lines))
    terms = {}
    for _, _, header, rows in tables:
        if all(c in header for c in SKOS):
            for row in rows:
                label = row["label"] or _name(row["term"])
                terms[_name(row["term"])] = {
                    "label": row["label"], "notation": row["notation"],
                    "title": " ".join(x for x in (row["notation"], label) if x),
                    "broader": [_name(b) for b in re.split(r"\s*,\s*", row["broader"]) if _name(b)]}
    base = ((config.get("extra") or {}).get("profile") or {}).get("base", "")
    for start, end, header, rows in reversed(tables):
        if all(c in header for c in SKOS):
            above = [line for line in lines[:start] if re.match(r"#{1,6} ", line)]
            level = len(above[-1].split(" ")[0]) if above else 1
            lines[start:end] = _as_text(rows, terms, level, base)
            continue
        for n in range(start + 2, end):  # header and separator lines stay as they are
            row = _cells(lines[n])
            name = _name(row[0])
            row[0] = f'<a id="{name}"></a>{row[0]}'
            if len(row) > 4:
                row[4] = _link_replaced(row[4])
            lines[n] = "| " + " | ".join(row) + " |"
    return "\n".join(lines) + "\n"
