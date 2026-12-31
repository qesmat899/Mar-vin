#!/usr/bin/env python3
"""UserPromptSubmit: erkennt an Mars Nachricht passende Skills und nennt sie Claude, damit er sie von selbst lädt.

Nur ein Hinweis: führt nichts aus, liest nur die Nachricht, speichert nichts. Neuer Skill → Zeile in REGELN ergänzen
(der Test tests/test_skill_wahl.py prüft, dass es jeden genannten Skill gibt).
"""
import json
import re
import sys

MAX_SKILLS = 5
HANDOFF_AB = 350_000  # Token; Autocompact griff vorher bei rund 460k
# find-skills läuft bei jeder echten Aufgabe mit (Mar, 30.12.2026): sobald ein Skill passt oder ein Auftrag erkennbar ist.
AUFTRAG = r"\b(mach|bau|erstell|schreib|änder|verbesser|plan|entwickel|entwirf|gestalt|optimier|analysier|recherchier|organisier|" \
          r"programmier|richte|hilf mir)e?\b|\b(ich (will|brauche|möchte)|kannst du|wie (kann|könnte|soll) ich)\b"
KEINE_SUCHE = r"\bkwa\b|pull request"
# Nur auf ausdrückliche Ansage: ändern Claudes Schreibstil, überschreiben Dateien, legen Issues an oder starten Unteragenten.
NUR_AUF_ANSAGE = {"caveman", "ultracave", "megacave", "caveman-help", "caveman-compress", "caveman-explore", "fable-loop",
                  "grill-me", "grill-with-docs", "ask-matt", "triage", "improve-codebase-architecture",
                  "setup-matt-pocock-skills", "to-spec", "to-tickets", "wayfinder", "implement", "implement-spec", "retro",
                  "code-review-matt"}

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
    (r"\bbrag\b|(launch|vorstellungs|website|shop)-?video|video (aus|von) .*(website|shop|seite)", ["brag-slim", "brag"]),
    (r"erklär-?(video|film)|explainer|motion ?graphics?|animierte[sn]? (video|film|karte|infografik)|thumbnail|vorschaubild",
     ["explainer-video"]),
    (r"\bfigma\b", ["figma"]),
    (r"\bremotion\b|after effects|\blottie\b", ["remotion-to-hyperframes"]),
    (r"video .*(nachbau|nachmach|nachgebaut)|(genau )?wie dieses video", ["reverse-any-video", "hyperframes"]),
    (r"video-?(serie|reihe)|(video|youtube)-?folgen?\b", ["style-sampling", "hyperframes"]),
    (r"hyperframes|untertitel|(video|clip)s? .*(schneid|zusammen|bearbeit|text|einblend)|video-?schnitt|text(e)? (ins|im|auf (das|dem)) video",
     ["hyperframes"]),
    (r"video .*(render|exportier)|\bmp4\b", ["hyperframes-cli"]),
    (r"bauchbinde|(video|clip)s? .*(übergang|übergänge|effekt)", ["hyperframes-registry"]),
    (r"hintergrundmusik|soundeffekt|sprecherstimme|voice-?over|transkri|musik (für|zu|unter)", ["media-use"]),
    (r"(live|html|interaktiv)\w*[- ]präsentation|sprechernotizen", ["slideshow"]),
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
    (r"varianten|prototyp|entwürfe", ["prototype", "ui-research"]),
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
    (r"a/?b-?test|variante a|testen welche", ["ab-testing"]),
    (r"chatgpt|perplexity|ki-?(suche|sichtbarkeit)|von ki (gefunden|empfohlen)|llms\.txt", ["ai-seo"]),
    (r"analytics|\bga4\b|kennzahlen|auswertung", ["analytics"]),
    (r"tracking|\bpixel\b|tag manager|\bgtm\b|conversions? api|\bcapi\b", ["conversion-tracking", "analytics"]),
    (r"attribution|woher .*(kund|verkäuf|bestellung)|welcher kanal", ["attribution"]),
    (r"app-?store|play store", ["aso"]),
    (r"backlinks?|linkaufbau|verlinkt werden", ["link-building"]),
    (r"verzeichnis|branchenbuch|directory|product hunt", ["directory-submissions"]),
    (r"seitenstruktur|navigation|menü|sitemap|seitenaufbau", ["site-architecture"]),
    (r"strukturierte daten|schema\.org|rich (snippets?|results?)", ["schema"]),
    (r"viele (seiten|landingpages)|programmatic", ["programmatic-seo"]),
    (r"pop-?ups?\b|overlay|exit-?intent", ["popups"]),
    (r"registrier|anmelde(formular|seite)|kundenkonto|sign-?up", ["signup"]),
    (r"onboarding|erste schritte (der|für) kund", ["onboarding"]),
    (r"paywall|upgrade-?(seite|fenster)", ["paywalls"]),
    (r"abwander|kündig|kunden (verlier|zurückgewinn|halten)|wiederkauf|\babo(s|modell)?\b", ["churn-prevention"]),
    (r"\bsms\b|whatsapp", ["sms"]),
    (r"lead-?magnet|freebie|checkliste zum download", ["lead-magnets"]),
    (r"kostenlose[sn]? (tool|werkzeug|rechner|quiz)|duftquiz", ["free-tools"]),
    (r"kaltakquise|cold (mail|email)|händler anschreiben|anschreiben an", ["cold-email", "prospecting"]),
    (r"b2b|großhandel|boutiquen|vertriebspartner|leads?\b", ["prospecting", "sales-enablement"]),
    (r"\bcrm\b|vertriebsprozess|sales-?prozess", ["revops"]),
    (r"co-?marketing|markenpartner|gemeinsame aktion", ["co-marketing"]),
    (r"community|discord|fangruppe", ["community-marketing"]),
    (r"presse|journalist|medienbericht|\bpr\b.*(text|arbeit|strategie)", ["public-relations"]),
    (r"\bmesse\b|\bevents?\b|webinar|pop-?up-?store|veranstaltung", ["events"]),
    (r"content-?(plan|strategie|ideen)|redaktionsplan|\bblog", ["content-strategy"]),
    (r"positionierung|marketing-?kontext|markenprofil", ["product-marketing"]),
    (r"psycholog|warum kaufen|kaufverhalten|überzeugen", ["marketing-psychology"]),
    (r"zweite meinung|marketing-?(rat|council)|verschiedene (meinungen|perspektiven)", ["marketing-council"]),
    (r"marketing .*(automatisier|routine)|wiederkehrende? marketing|marketing-?loop", ["marketing-loops"]),
    (r"vergleichsseite|\balternative zu\b|\bvs\.?\b", ["competitors"]),
    (r"wie (ist|sind|hat|haben) .*(gewachsen|groß geworden|erfolgreich)|nachmachen", ["reverse-engineer-marketing"]),
    (r"design-?system|design-?tokens?|farbvariablen", ["design-system"]),
    (r"tailwind", ["ui-styling", "ui-ux-pro-max"]),
    (r"inspiration|wie machen (das )?(andere|gute)|referenzen? (für|such)", ["ui-research"]),
    (r"wie (heißt|nennt man) .*(effekt|animation|bewegung)", ["animation-vocabulary"]),
    (r"wie (bei )?apple|apple-?(stil|look)|liquid glass", ["apple-design"]),
    (r"nacheinander (einblend|erschein|auftauch)|gestaffelt|choreograf", ["choreograph"]),
    (r"kaputt ?(machen|testen)|lange(r|n)? texte? .*(layout|seite)|randfälle", ["break-ui"]),
    (r"merk dir .*(design|stil|geschmack)|mein (geschmack|stil)|so mag ich", ["learn-taste"]),
    (r"welche (bibliothek|library)|ui-?bibliothek", ["pick-ui-library"]),
    (r"\btoasts?\b|sonner|hinweis-?meldung", ["ask-sonner"]),
    (r"welche[rn]? (ui|design|emil)-?skill", ["ask-emil"]),
    (r"gsap .*(timeline|sequenz|ablauf)|animations-?(ablauf|sequenz)", ["gsap-timeline"]),
    (r"text(e)? .*(buchstab|zeichen|wort) .*(animier|einblend)|splittext|morph|gsap-?plugin", ["gsap-plugins"]),
    (r"gsap .*(react|next)", ["gsap-react"]),
    (r"gsap .*(vue|svelte|nuxt)", ["gsap-frameworks"]),
    (r"gsap .*(utils|clamp|snap)", ["gsap-utils"]),
    (r"(animation|scroll\w*) .*(langsam|ruckel|hakt)|ruckel", ["gsap-performance"]),
    (r"expo\b|react native", ["animate-expo"]),
    (r"\bswift(ui)?\b|iphone-?app|\bios-?app", ["write-swift"]),
    (r"fehler|funktioniert nicht|geht nicht|kaputt|\bbug\b", ["investigate-first", "surgical-patch"]),
    (r"aufräumen|refactor|code .*(vereinfach|umbau)", ["safe-refactor"]),
    (r"umzieh|umzug|migrier|migration", ["migration"]),
    (r"neue funktion|feature|programmier", ["lean-build"]),
    (r"(teste|überprüf|kontrollier)\w* (ob|das|die|den|alles)|läuft alles", ["verify-and-stop"]),
    (r"code-?review|pull request (prüf|review)", ["caveman-review"]),
    (r"commit-?(text|nachricht|message)", ["caveman-commit"]),
    (r"token (spar|verbrauch)|api-?kosten|ki-?kosten", ["headroom"]),
    (r"skill (für|zu) .*(bauen|erstellen)|eigenen skill|neues fachgebiet", ["fable-domain"]),
    (r"schritt für schritt|gründlich|große aufgabe|komplette[rsn]? (umbau|plan|projekt)", ["fable-method"]),
    (r"wie (ist|hängt) .*(aufgebaut|zusammen)|projekt-?(karte|übersicht)|\bunderstand\b|erklär\w* .*(repo|projekt|code)",
     ["understand-anything"]),
    (r"\bcouncil\b|\b(codex|gemini)\b|(andere|zweite)[nr]? ki\b", ["council"]),
    (r"welches (ki-?)?modell|\bclaudex\b", ["claudex-route"]),
    (r"playwright|screenshot|bildschirmfoto|im (echten )?browser|klick\w* .*durch|kaufweg|(shop|seite|warenkorb) .*test", ["playwright-cli"]),
    (r"\btrace\b", ["playwright-trace"]),
    (r"komponenten?-?tests?\b", ["playwright-component-testing"]),
    (r"\bgrill(e|en)?\b|frag mich aus|stell mir .*fragen|(plan|idee|entscheidung) .*(hinterfrag|durchdenk|auf herz)", ["grilling"]),
    (r"fragebogen|fragenliste|fragen (an|für) (die |den |meinen? )?(fabrik|steuerberater|lieferant|anwalt|bewerter)", ["to-questionnaire"]),
    (r"versteh\w* (ich |das )?(ich |das )?nicht|nicht verstanden|einfacher erklär|erklär\w* .*einfach", ["wait-what"]),
    (r"bring mir .*\bbei\b|(will|möchte) .*\blernen\b", ["teach"]),
    (r"handoff|übergabe(text|dokument| an)", ["handoff"]),
    (r"recherch|primärquelle", ["research"]),
    (r"hartnäckig\w* fehler|(fehler|bug) .*(immer wieder|schon wieder|ursache)|debugg", ["diagnosing-bugs"]),
    (r"\btdd\b|testgetrieben|tests? zuerst", ["tdd"]),
    (r"(logik|ablauf) .*(ausprobier|prototyp|durchspiel)", ["prototype-matt"]),
    (r"schnittstelle .*(entwerf|entwurf|gestalt)|code-?(struktur|architektur)", ["codebase-design"]),
    (r"fachbegriffe|glossar", ["domain-modeling"]),
    (r"(einrichtungs|setup)-?(assistent|skript)|durch die einrichtung führ", ["wizard"]),
    (r"(pull request|\bpr\b)-?.*(text|beschreibung)", ["pr"]),
    (r"claude\.md|agents\.md|skill\.md", ["writing-for-agents"]),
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
    if (gefunden or re.search(AUFTRAG, text, re.I)) and not re.search(KEINE_SUCHE, text, re.I):
        auswahl.append("find-skills")
    return auswahl


def kontext_tokens(pfad):
    """Größe des Gesprächs laut letzter Antwort im Verlauf; 0, wenn nicht lesbar."""
    try:
        with open(pfad, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 3_000_000))
            zeilen = f.read().decode("utf-8", "ignore").splitlines()
    except (OSError, TypeError):
        return 0
    for zeile in reversed(zeilen):
        try:
            d = json.loads(zeile)
            if d.get("type") == "assistant" and not d.get("isSidechain"):
                u = d["message"]["usage"]
                return sum(u.get(k) or 0 for k in
                           ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    return 0


def main():
    try:
        daten = json.load(sys.stdin)
        skills = waehle(daten.get("prompt") or "")
        groesse = kontext_tokens(daten.get("transcript_path"))
    except Exception:  # noqa: BLE001 – ein Hook darf Mars Nachricht nie blockieren
        return
    if groesse >= HANDOFF_AB:
        print(f"Gespräch ist lang ({groesse // 1000}k Token), Autocompact ist aus. Diese Nachricht erledigen, danach Skill "
              "handoff laden, Übergabe als Markdown-Block ausgeben und Mar eine neue Session vorschlagen. Gibt es schon eine "
              "aktuelle Übergabe: nur kurz daran erinnern.")
    if skills:
        print("Automatische Skill-Wahl (Stichwörter in Mars Nachricht): " + ", ".join(skills) + ". Mar möchte, dass "
              "Skills ohne Ansage genutzt werden. Lade davon mit dem Skill-Werkzeug, was zur Aufgabe wirklich passt, "
              "bevor du loslegst; Unpassendes weglassen, bereits Geladenes nicht erneut laden. find-skills: eine kurze Suche je "
              "Aufgabe, Funde nur vorschlagen. Regeln: CLAUDE.md, "
              "Abschnitt „Skills automatisch nutzen“.")


if __name__ == "__main__":
    main()
