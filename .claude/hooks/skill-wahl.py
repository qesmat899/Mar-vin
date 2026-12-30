#!/usr/bin/env python3
"""UserPromptSubmit: erkennt an Mars Nachricht passende Skills und nennt sie Claude, damit er sie von selbst lädt.

Nur ein Hinweis: führt nichts aus, liest nur die Nachricht, speichert nichts. Neuer Skill → Zeile in REGELN ergänzen
(der Test tests/test_skill_wahl.py prüft, dass es jeden genannten Skill gibt).
"""
import json
import re
import sys

MAX_SKILLS = 5
# Bei Website- und Shop-Design immer zusätzlich nach weiteren Skills suchen (Mar, 30.12.2026)
DESIGN_SKILLS = {"ui-ux-pro-max", "impeccable", "ui-komponenten", "gsap-core", "lenis", "emil-design-eng", "mobile-native",
                 "motionsites-web-builder", "cinematic-scroll-websites", "3d-website-builder", "hallmark"}

# (Muster, Skills). Muster gelten ohne Groß-/Kleinschreibung. Reihenfolge = Vorrang.
REGELN = [
    (r"cpnp|cpsr|\binci\b|\bifra\b|allergen|kennzeichnung|etikett|kosmetik-?(vo|recht|verordnung)|compliance|rechtlich|"
     r"claims?\b|darf ich .*(verkaufen|schreiben|behaupten)", ["azizam-compliance-auditor"]),
    (r"\bmarge|deckungsbeitrag|stückkosten|break-?even|\broas\b|\bcac\b|rentab|lohnt sich|kalkul|\bcm[12]\b",
     ["azizam-unit-economics"]),
    (r"lieferant|nachbestell|bestand\b|mindestmenge|\bmoq\b|einkauf|beschaff|flakons? (bestell|kauf|such)",
     ["azizam-procurement-inventory"]),
    (r"produktdaten|stammdaten|duftnoten|datensatz", ["azizam-product-data"]),
    (r"soll(en)? (ich|wir) .*(launch|verkauf|starten|bestell|kaufen|aufnehmen)|entscheidungsvorlage|go oder|freigeben",
     ["azizam-ceo-orchestrator"]),
    (r"\bvideos?\b|\bclips?\b|\breels?\b|\bkling\b|google flow|\bveo\b|storyboard", ["ki-video"]),
    (r"\b3-?d\b|three\.?js|webgl|(flakon|produkt) .*(dreh|rotier)", ["3d-website-builder"]),
    (r"cinematic|kino|filmisch|wie (ein|im) film|scroll-?(story|film|telling)|geschichte beim scrollen",
     ["cinematic-scroll-websites"]),
    (r"virtuelle[rn]? (rundgang|laden)|begehbar", ["walk-in"]),
    (r"landing-?(page|seite)|\bhero\b|neue (website|webseite|startseite)|wow-?effekt|motionsites", ["motionsites-web-builder", "hallmark"]),
    (r"scroll\w*(animation|effekt|telling)|beim scrollen|parallax|scrolltrigger|\bgsap\b",
     ["gsap-core", "gsap-scrolltrigger"]),
    (r"\blenis\b|(weich|sanft|smooth)\w* scroll", ["lenis"]),
    (r"animation|animier|bewegung|übergang|hover", ["emil-design-eng", "ui-komponenten"]),
    (r"design|gestalt|layout|farb(e|en|palette)\b|schrift(art|en)?\b|typograf|\bui\b|\bux\b|schöner|moderner|luxuriöser|"
     r"(start|produkt|landing|shop)-?seite .*(bau|änder|verbesser|neu|prüf)|theme|section|barrierefrei|web-?(site|seite)|homepage|(on)?line-?shop|\bshop\b .*(bau|änder|verbesser|neu|prüf|aussehen)",
     ["ui-ux-pro-max", "impeccable", "ui-komponenten"]),
    (r"hintergrund|partikel|shader|slider|karussell|marquee|effekt|komponente|react ?bits|shadcn|aceternity|magic ?ui|21st",
     ["ui-komponenten"]),
    (r"mobil(e|ansicht)|auf dem handy|handy-?ansicht|smartphone", ["mobile-native", "ui-ux-pro-max"]),
    (r"ruckel|springt|verschiebt sich|layout ?shift", ["fix-layout-shift", "improve-animations"]),
    (r"wischen|swipe|ziehen|\bdrag\b", ["gestures"]),
    (r"hallmark|ki-?(look|design)|nach ki aus|generiert aus", ["hallmark", "impeccable"]),
    (r"astryx|react-?(oberfläche|app|komponente)|duftberater .*(design|aussehen|oberfläche)", ["astryx", "ui-komponenten"]),
    (r"\bfable\b|prüf\w* (das |es )?(nochmal|noch mal|nach)\b|wirklich (fertig|erledigt)|hat das (wirklich )?(funktioniert|geklappt)", ["fable-judge"]),
    (r"\bbanner\b|titelbild|werbebanner", ["banner-design"]),
    (r"\blogo\b|visitenkarte|corporate|\bicons?\b", ["design", "brand"]),
    (r"präsentation|slides?\b|folien", ["slides"]),
    (r"varianten|prototyp|entwürfe", ["prototype"]),
    (r"conversion|warenkorbabbr|kaufen (zu )?wenig|mehr (verkäufe|bestellungen)|checkout", ["cro"]),
    (r"produkttext|produktbeschreibung|werbetext|shop-?text|slogan|überschrift|texte? (schreib|für)|formulier",
     ["copywriting"]),
    (r"(text|texte) .*(verbesser|überarbeit|korrigier|kürz)|korrekturles", ["copy-editing"]),
    (r"instagram|tiktok|\bpost(s|ing)?\b|caption|hashtag|social media|\bstor(y|ies)\b", ["social"]),
    (r"werbeanzeige|anzeigen?\b|\bads?\b|meta ads|kampagne", ["ads", "ad-creative"]),
    (r"influencer|creator|kooperation|\bugc\b", ["influencer-marketing"]),
    (r"newsletter|e-?mail-?(kampagne|strecke|serie|marketing)|willkommensmail|klaviyo", ["emails"]),
    (r"\bseo\b|google-?(ranking|suche)|meta-?beschreibung|gefunden werden", ["seo-audit"]),
    (r"rabatt|angebot(e|s)?\b|bundle|gutschein|probierset|geschenkset", ["offers", "azizam-unit-economics"]),
    (r"\bpreise? .*(änder|erhöh|senk|festleg|strategie)|preisstrategie|preisgestaltung|was soll .* kosten",
     ["pricing", "azizam-unit-economics"]),
    (r"launch|\bdrop\b|pre-?sale|markteinführung", ["launch"]),
    (r"wettbewerb|konkurren", ["competitor-profiling"]),
    (r"kundenstimmen|bewertungen auswert|zielgruppe|persona", ["customer-research"]),
    (r"produktfoto|produktbild|(bild|foto)(er|s)? .*(erstell|generier|bearbeit)", ["image"]),
    (r"marketing-?plan|marketingstrategie", ["marketing-plan"]),
    (r"marketing-?idee|ideen für", ["marketing-ideas"]),
    (r"empfehlungsprogramm|freunde werben", ["referrals"]),
    (r"skills? (für|such|find|install)|gibt es (einen|ein) skill|skills\.sh", ["find-skills"]),
]


def waehle(text):
    """Passende Skills zur Nachricht, ohne Doppelte, höchstens MAX_SKILLS plus find-skills."""
    text = re.sub(r"<pasted_content.*?</pasted_content[^>]*>", " ", text, flags=re.S)
    text = re.sub(r"https?://\S+", " ", text)[:3000]
    if text.lstrip().startswith("/"):
        return []
    gefunden = []
    for muster, skills in REGELN:
        if re.search(muster, text, re.I):
            gefunden += [s for s in skills if s not in gefunden]
    auswahl = [s for s in gefunden if s != "find-skills"][:MAX_SKILLS]
    if "find-skills" in gefunden or DESIGN_SKILLS & set(gefunden):
        auswahl.append("find-skills")
    return auswahl


def main():
    try:
        text = json.load(sys.stdin).get("prompt") or ""
        skills = waehle(text)
    except Exception:  # noqa: BLE001 – ein Hook darf Mars Nachricht nie blockieren
        return
    if skills:
        print("Automatische Skill-Wahl (Stichwörter in Mars Nachricht): " + ", ".join(skills) + ". Mar möchte, dass "
              "Skills ohne Ansage genutzt werden. Lade davon mit dem Skill-Werkzeug, was zur Aufgabe wirklich passt, "
              "bevor du loslegst; Unpassendes weglassen, bereits Geladenes nicht erneut laden. Regeln: CLAUDE.md, "
              "Abschnitt „Skills automatisch nutzen“.")


if __name__ == "__main__":
    main()
