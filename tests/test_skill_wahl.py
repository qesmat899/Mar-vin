"""Tests für die automatische Skill-Wahl (.claude/hooks/skill-wahl.py)."""

import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude/hooks/skill-wahl.py"
spec = importlib.util.spec_from_file_location("skill_wahl", HOOK)
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)


class SkillWahlTest(unittest.TestCase):
    def test_alle_skills_existieren(self):
        for _, skills in sw.REGELN:
            for s in skills:
                self.assertTrue((ROOT / ".claude/skills" / s / "SKILL.md").exists(), s)

    def test_jeder_skill_hat_einen_ausloeser(self):
        genannt = {s for _, skills in sw.REGELN for s in skills}
        vorhanden = {p.parent.name for p in (ROOT / ".claude/skills").glob("*/SKILL.md")}
        self.assertEqual(vorhanden - genannt - sw.NUR_AUF_ANSAGE - {"video"}, set())  # video: ki-video hat Vorrang
        for s in genannt - {"ask-emil"}:
            kopf = (ROOT / ".claude/skills" / s / "SKILL.md").read_text("utf-8").split("\n---", 1)[0]
            self.assertNotIn("disable-model-invocation: true", kopf, s)

    def test_handoff_bei_langem_gespraech(self):
        with tempfile.TemporaryDirectory() as d:
            for tokens, erwartet in [(sw.HANDOFF_AB - 1, False), (sw.HANDOFF_AB, True)]:
                verlauf = pathlib.Path(d) / "v.jsonl"
                verlauf.write_text(json.dumps({"type": "assistant", "message": {"usage": {
                    "input_tokens": 1, "cache_read_input_tokens": tokens - 1}}}) + "\nkaputt\n")
                aus = subprocess.run([sys.executable, str(HOOK)], capture_output=True, text=True,
                                     input=json.dumps({"prompt": "ok", "transcript_path": str(verlauf)}))
                self.assertEqual("handoff" in aus.stdout, erwartet)
        self.assertEqual(sw.kontext_tokens(None), 0)

    def test_typische_nachrichten(self):
        for text, erwartet in [
            ("mach die Produktseite von Velvet Vanilla schöner", "ui-ux-pro-max"),
            ("Ich will dass sich der Flakon beim Scrollen dreht", "gsap-scrolltrigger"),
            ("schreib mir einen Produkttext für Calura", "copywriting"),
            ("mach ein Video für Yalda", "ki-video"),
            ("darf ich Duna schon verkaufen?", "azizam-compliance-auditor"),
            ("lohnt sich das Probierset?", "azizam-unit-economics"),
            ("Idee für einen TikTok Post", "social"),
            ("gibt es einen Skill für Etiketten", "find-skills"),
            ("baue einen Hintergrund mit Nebel", "ui-komponenten"),
            ("mach ein Launch-Video aus meiner Website", "brag-slim"),
            ("mach ein Erklärvideo über Duftnoten", "explainer-video"),
            ("wie ist der Duftberater aufgebaut?", "understand-anything"),
            ("der Warenkorb funktioniert nicht", "investigate-first"),
            ("zeig mir 3 Varianten vom Button", "prototype"),
            ("wie bekomme ich Backlinks?", "link-building"),
            ("mach Untertitel auf den Kling-Clip", "hyperframes"),
            ("brauche Hintergrundmusik für den Clip", "media-use"),
            ("frag mal Codex was er davon hält", "council"),
            ("mach einen Screenshot vom Shop", "playwright-cli"),
            ("teste den Kaufweg im Shop", "playwright-cli"),
            ("frag mich aus zu meinem Launch-Plan", "grilling"),
            ("mach mir einen Fragebogen für die Fabrik", "to-questionnaire"),
            ("das verstehe ich nicht", "wait-what"),
            ("bring mir Shopify bei", "teach"),
        ]:
            self.assertIn(erwartet, sw.waehle(text), text)

    def test_jede_aufgabe_sucht_weitere_skills(self):
        for text in ("mach die Startseite luxuriöser", "Flakon dreht sich beim Scrollen mit Animation und neuem Design",
                     "es geht um Website Design und Shop Design", "die Handy-Ansicht ist kaputt", "Slider für die Düfte",
                     "baue eine Landingpage", "3D Flakon", "die Seite sieht nach KI aus", "lohnt sich das Probierset?",
                     "ich brauche eine Liste mit Verpackungen", "schreib mir eine Antwort"):
            self.assertIn("find-skills", sw.waehle(text), text)
        self.assertNotIn("find-skills", sw.waehle("Idee für einen TikTok Post, kwa"))

    def test_kein_treffer(self):
        for text in ("ja", "danke, passt", "Pull Request erstellen", "kwa", "/code-review design",
                     "https://github.com/x/design-video", "wie spät ist es?",
                     '<pasted_content id="1">Video Design</pasted_content id="1"> was heißt das?'):
            self.assertEqual(sw.waehle(text), [], text)

    def test_begrenzt_und_ohne_doppelte(self):
        r = sw.waehle("Design Animation Video Rabatt Launch Instagram Newsletter Marge CPNP")
        self.assertLessEqual(len(r), sw.MAX_SKILLS + 1)
        self.assertEqual(len(r), len(set(r)))

    def test_hook_blockiert_nie(self):
        for eingabe in ("", "kaputt", "[]", json.dumps({"prompt": None}), json.dumps({"prompt": "Design"})):
            p = subprocess.run([sys.executable, str(HOOK)], input=eingabe, capture_output=True, text=True)
            self.assertEqual((p.returncode, p.stderr), (0, ""), eingabe)


if __name__ == "__main__":
    unittest.main()
