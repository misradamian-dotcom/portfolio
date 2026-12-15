"""Bewerbungs-Generator
Erzeugt aus einem Profil (profil.json) und einer Stellenbeschreibung (stelle.json)
einen passenden Lebenslauf, ein Anschreiben (beide als PDF) und einen Mailtext.

Die Anpassung an die Stelle passiert über Schlagworte: Jeder Punkt im Profil trägt
Tags. Punkte, die zu den Schlagworten der Stelle passen, werden nach oben sortiert,
unpassende Punkte fallen weg.

Aufruf:
    python generator.py --profil beispiel/profil.json --stelle beispiel/stelle.json --out ausgabe
"""
import argparse
import json
from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer

ACCENT = colors.HexColor("#1f4e79")
GRAY = colors.HexColor("#555555")

H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=ACCENT)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11, leading=14,
                    textColor=ACCENT, spaceBefore=10, spaceAfter=3)
BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=13.5, alignment=TA_LEFT)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=9, textColor=GRAY)
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=10, bulletIndent=0, spaceAfter=1)
BOLD = ParagraphStyle("bold", parent=BODY, fontName="Helvetica-Bold")


def punktzahl(tags, schlagworte):
    """Zählt, wie viele Tags eines Punktes zu den Schlagworten der Stelle passen."""
    return len(set(t.lower() for t in tags) & set(s.lower() for s in schlagworte))


def passende(punkte, schlagworte, maximal):
    """Sortiert Punkte nach Passung, behält die besten und lässt Punkte ohne Treffer weg."""
    bewertet = [(punktzahl(p.get("tags", []), schlagworte), i, p) for i, p in enumerate(punkte)]
    bewertet.sort(key=lambda x: (-x[0], x[1]))
    treffer = [p for score, _, p in bewertet if score > 0][:maximal]
    return treffer


def anrede(stelle):
    """Baut die Anrede aus dem Ansprechpartner, zum Beispiel 'Frau Erika Beispiel' -> 'Sehr geehrte Frau Beispiel'."""
    name = stelle.get("ansprechpartner", "").split()
    if len(name) >= 2 and name[0] in ("Frau", "Herr"):
        form = "Sehr geehrte" if name[0] == "Frau" else "Sehr geehrter"
        return f"{form} {name[0]} {name[-1]}"
    return "Sehr geehrte Damen und Herren"


def lebenslauf(profil, stelle, pfad):
    sw = stelle["schlagworte"]
    doc = SimpleDocTemplate(str(pfad), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                            topMargin=18 * mm, bottomMargin=16 * mm, title=f"Lebenslauf {profil['name']}")
    s = [Paragraph(profil["name"], H1),
         Paragraph(f"{profil['adresse']}  |  {profil['telefon']}  |  {profil['email']}", SMALL),
         Spacer(1, 3), HRFlowable(width="100%", thickness=1, color=ACCENT), Spacer(1, 4),
         Paragraph("Profil", H2),
         Paragraph(f"{profil['status']}. {stelle['profil_satz']}", BODY)]

    kenntnisse = passende(profil["kenntnisse"], sw, 5)
    if kenntnisse:
        s.append(Paragraph("Kenntnisse", H2))
        for k in kenntnisse:
            s.append(Paragraph(k["text"], BULLET, bulletText="•"))

    s.append(Paragraph("Erfahrung", H2))
    for st in profil["stationen"]:
        punkte = passende(st["punkte"], sw, 3)
        s.append(Paragraph(f"{st['titel']}, {st['ort']}", BOLD))
        s.append(Paragraph(st["zeitraum"], SMALL))
        for p in punkte:
            s.append(Paragraph(p["text"], BULLET, bulletText="•"))
        s.append(Spacer(1, 4))

    s.append(Paragraph("Bildung", H2))
    for b in profil["bildung"]:
        s.append(Paragraph(b["text"], BULLET, bulletText="•"))
    s.append(Paragraph("Sprachen", H2))
    s.append(Paragraph(", ".join(profil["sprachen"]), BODY))
    doc.build(s)


def anschreiben(profil, stelle, pfad):
    sw = stelle["schlagworte"]
    alle = [p for st in profil["stationen"] for p in st["punkte"]]
    belege = passende(alle, sw, 3)
    doc = SimpleDocTemplate(str(pfad), pagesize=A4, leftMargin=22 * mm, rightMargin=22 * mm,
                            topMargin=20 * mm, bottomMargin=18 * mm, title=f"Anschreiben {profil['name']}")
    heute = date.today().strftime("%d.%m.%Y")
    s = [Paragraph(profil["name"], BOLD),
         Paragraph(f"{profil['adresse']}<br/>{profil['telefon']}  |  {profil['email']}", SMALL),
         Spacer(1, 14),
         Paragraph(f"{stelle['firma']}<br/>{stelle.get('ansprechpartner', '')}<br/>{stelle['adresse']}", BODY),
         Spacer(1, 10), Paragraph(heute, BODY), Spacer(1, 10),
         Paragraph(f"Bewerbung: {stelle['stelle']}", BOLD), Spacer(1, 10),
         Paragraph(f"{anrede(stelle)},", BODY), Spacer(1, 6)]
    einstieg = stelle["einstieg"].format(start=stelle["start"], dauer=stelle["dauer"])
    s += [Paragraph(einstieg, BODY), Spacer(1, 6)]
    if belege:
        s.append(Paragraph("Dazu bringe ich mit:", BODY))
        for b in belege:
            s.append(Paragraph(b["text"], BULLET, bulletText="•"))
        s.append(Spacer(1, 6))
    s += [Paragraph(stelle["motivation"], BODY), Spacer(1, 6),
          Paragraph(stelle["schluss"], BODY), Spacer(1, 12),
          Paragraph("Mit freundlichen Grüßen", BODY), Spacer(1, 18), Paragraph(profil["name"], BODY)]
    doc.build(s)


def mailtext(profil, stelle, pfad):
    text = (f"Betreff: Bewerbung {stelle['stelle']}, {profil['name']}\n\n"
            f"{anrede(stelle)},\n\n"
            f"anbei sende ich Ihnen meine Bewerbung für {stelle['stelle']} ab dem {stelle['start']}. "
            f"Lebenslauf und Anschreiben finden Sie im Anhang.\n\n"
            f"Viele Grüße\n{profil['name']}\n{profil['telefon']}\n")
    Path(pfad).write_text(text, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Bewerbungsunterlagen aus Profil und Stelle erzeugen")
    ap.add_argument("--profil", required=True)
    ap.add_argument("--stelle", required=True)
    ap.add_argument("--out", default="ausgabe")
    a = ap.parse_args()
    profil = json.loads(Path(a.profil).read_text(encoding="utf-8"))
    stelle = json.loads(Path(a.stelle).read_text(encoding="utf-8"))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    lebenslauf(profil, stelle, out / "Lebenslauf.pdf")
    anschreiben(profil, stelle, out / "Anschreiben.pdf")
    mailtext(profil, stelle, out / "mail_entwurf.txt")
    print(f"Fertig: {out}/Lebenslauf.pdf, Anschreiben.pdf, mail_entwurf.txt")


if __name__ == "__main__":
    main()
