import { useEffect, useMemo, useRef, useState } from 'react';
import { AnimatePresence, MotionConfig, motion } from 'motion/react';
import { FRAGEN, JAHRESZEITEN, MAX_FREITEXT, NACHJUSTIEREN, jahreszeit } from './logik.js';
import { naechsteFrage, antwortUebernehmen } from '../lib/gespraech.js';
import { produktProfil } from '../lib/profil.js';
import { anpassen } from '../lib/matching.js';
import { berateLokal } from '../lib/lokal.js';

// Adaptive Beratung (Muster nach 21st.dev „Questionnaire“): eine Frage pro Schritt, große Antwortzeilen,
// eigene Worte direkt bei der Frage, Zurück jederzeit. Welche Frage kommt, entscheidet die Engine (lib/gespraech.js).
// Antwortfelder (21.11.2026, Wunsch Mar): Creme mit einem Hauch Gold, Tinte als Schrift, feine Goldlinie,
// dunkle Buchstaben-Taste als kleiner Kontrast. Lichtschein folgt dem Zeiger (Muster nach Magic UI „magic-card“, MIT),
// beim Wählen ein kurzer Goldglanz (nach Magic UI „shine-border“, MIT). Bei reduzierter Bewegung kein Glanz.
const EASE = [0.2, 0.7, 0.1, 1];
const API_TIMEOUT_MS = 15000;
const TASTEN = 'ABCDEFGHIJ';
const BESTAETIGEN_MS = 230; // kurz zeigen, was gewählt wurde, dann weiter

function Haken() {
  return (
    <svg viewBox="0 0 16 16" width="13" height="13" aria-hidden="true" focusable="false">
      <path d="M3.2 8.4 6.5 11.6 12.8 4.6" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
}

// Lichtschein: Zeigerposition als CSS-Variablen, ohne React-State (kein Neurendern bei jeder Bewegung).
function zeigerFolgen(e) {
  const el = e.currentTarget;
  const r = el.getBoundingClientRect();
  el.style.setProperty('--mx', `${e.clientX - r.left}px`);
  el.style.setProperty('--my', `${e.clientY - r.top}px`);
}

function Feld({ option, gewaehlt, mehrfach, onClick, index, taste }) {
  return (
    <motion.button type="button" onClick={onClick} onPointerMove={zeigerFolgen}
      aria-pressed={mehrfach ? gewaehlt : undefined} aria-keyshortcuts={taste}
      data-gewaehlt={gewaehlt ? 'true' : 'false'}
      initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.25, delay: index * 0.035, ease: EASE }}
      whileTap={{ scale: 0.985 }}
      className="azb-feld tw-flex tw-min-h-[68px] tw-w-full tw-items-center tw-gap-4 tw-rounded-[4px] tw-px-4 tw-py-3.5 tw-text-left md:tw-px-5">
      <span className="azb-glanz" aria-hidden="true" />
      <span className="azb-taste" aria-hidden="true">{gewaehlt ? <Haken /> : taste}</span>
      <span className="tw-relative tw-min-w-0">
        <span className="azb-feld__titel">{option.label}</span>
        {option.sub && <span className="azb-feld__sub">{option.sub}</span>}
      </span>
    </motion.button>
  );
}

function Fortschritt({ anzahl, fastFertig }) {
  return (
    <div className="tw-flex tw-items-center tw-gap-3 tw-text-[0.85rem] tw-text-grau" aria-live="polite">
      <span className="tw-flex tw-gap-1.5" aria-hidden="true">
        {[0, 1, 2, 3, 4].map((i) => (
          <span key={i} className={`tw-h-1.5 tw-w-6 tw-rounded-full tw-transition-colors tw-duration-300 ${i < anzahl ? 'tw-bg-gold' : i === anzahl ? 'tw-bg-gold/50' : 'tw-bg-creme/15'}`} />
        ))}
      </span>
      <span>{fastFertig ? 'Fast geschafft' : `Frage ${anzahl + 1}`}</span>
    </div>
  );
}

function Frage({ frage, onAntwort, onZurueck, kannZurueck, fokus }) {
  const [auswahl, setAuswahl] = useState([]);
  const [einzeln, setEinzeln] = useState(null); // gewählte Antwort, kurz sichtbar vor dem Weiterblättern
  const [text, setText] = useState('');
  const titel = useRef(null);
  const timer = useRef(0);
  const mehrfach = Boolean(frage.mehrfach);
  const weiter = () => onAntwort(mehrfach ? auswahl : null, text.trim());

  const waehlen = (id) => {
    if (mehrfach) { setAuswahl((a) => (a.includes(id) ? a.filter((x) => x !== id) : [...a, id])); return; }
    if (einzeln) return; // Doppelklick ignorieren
    setEinzeln(id);
    timer.current = window.setTimeout(() => onAntwort(id, text.trim()), BESTAETIGEN_MS);
  };
  useEffect(() => () => window.clearTimeout(timer.current), []);

  // Das geklickte Feld verschwindet mit der alten Frage: Fokus auf die neue Frage, damit Tastatur und
  // Screenreader an der richtigen Stelle weitermachen. Beim ersten Laden der Seite nie Fokus nehmen.
  useEffect(() => {
    if (fokus && titel.current) titel.current.focus({ preventScroll: true });
  }, [fokus]);

  // Buchstaben-Tasten (A, B, C …) wählen eine Antwort, solange der Fokus im Berater ist.
  const tasten = (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.repeat) return;
    const ziel = e.target.tagName;
    if (ziel === 'TEXTAREA' || ziel === 'INPUT' || ziel === 'SELECT') return;
    const i = TASTEN.indexOf((e.key || '').toUpperCase());
    if (i < 0 || i >= frage.optionen.length || e.key.length !== 1) return;
    e.preventDefault();
    waehlen(frage.optionen[i].id);
  };

  return (
    <motion.div key={frage.id} onKeyDown={tasten} initial={{ opacity: 0, x: 16 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -16 }} transition={{ duration: 0.25, ease: EASE }}>
      <h3 ref={titel} tabIndex={-1} className="tw-max-w-[28ch] tw-text-[1.75rem] tw-leading-tight focus:tw-outline-none md:tw-text-[2.3rem]">{frage.frage}</h3>
      {frage.hinweis && <p className="tw-mt-2 tw-text-[0.95rem] tw-text-grau">{frage.hinweis}</p>}
      <div className={`tw-mt-6 tw-grid tw-gap-3 ${frage.optionen.length > 4 ? 'md:tw-grid-cols-2' : 'md:tw-max-w-[640px]'}`} role="group" aria-label={frage.frage}>
        {frage.optionen.map((o, i) => (
          <Feld key={o.id} option={o} index={i} taste={TASTEN[i]} mehrfach={mehrfach}
            gewaehlt={mehrfach ? auswahl.includes(o.id) : einzeln === o.id}
            onClick={() => waehlen(o.id)} />
        ))}
      </div>
      {frage.freitext && (
        <label className="tw-mt-6 tw-block md:tw-max-w-[640px]">
          <span className="tw-text-[0.95rem] tw-text-creme/85">{frage.id === 'stil' ? 'Oder sag es in deinen Worten' : 'Sonst noch etwas, das du nicht magst?'}</span>
          <textarea value={text} maxLength={MAX_FREITEXT} rows={2} onChange={(e) => setText(e.target.value)}
            placeholder={frage.id === 'stil' ? 'z. B. „Etwas Warmes für den Abend, nicht zu süß“' : 'z. B. „Kein Oud, bitte nichts Blumiges“'}
            className="azb-eingabe tw-mt-2 tw-block tw-w-full tw-resize-none tw-rounded-[4px] tw-p-4 tw-text-[1rem]" />
        </label>
      )}
      <div className="tw-mt-7 tw-flex tw-flex-wrap tw-items-center tw-gap-x-6 tw-gap-y-3">
        {(mehrfach || (frage.freitext && text.trim())) && (
          <button type="button" onClick={weiter}
            className="azb-weiter tw-inline-flex tw-min-h-[52px] tw-items-center tw-px-8 tw-text-[0.95rem] tw-font-medium">
            {mehrfach && !auswahl.length && !text.trim() ? 'Nein, nichts davon' : 'Weiter'}
          </button>
        )}
        {kannZurueck && <button type="button" onClick={onZurueck} className="tw-min-h-[44px] tw-text-[0.95rem] tw-text-grau hover:tw-text-gold2">← Zurück</button>}
      </div>
    </motion.div>
  );
}

function Laden() {
  return (
    <motion.div key="laden" className="tw-flex tw-min-h-[260px] tw-flex-col tw-items-center tw-justify-center tw-text-center" role="status"
      initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}>
      <motion.span className="tw-block tw-h-px tw-w-40 tw-bg-gradient-to-r tw-from-transparent tw-via-gold2 tw-to-transparent"
        animate={{ scaleX: [0.2, 1, 0.2] }} transition={{ duration: 1.4, repeat: Infinity, ease: 'easeInOut' }} />
      <p className="tw-mt-5 tw-font-serif tw-text-[1.6rem]">Wir suchen deinen Duft …</p>
    </motion.div>
  );
}

function Ergebnis({ ergebnis, discovery, onJustieren, onNeu, onZurueck, justiert }) {
  const [top, ...alt] = ergebnis.empfehlungen;
  if (!top) {
    return (
      <motion.div key="leer" initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="tw-max-w-[640px] tw-py-6" aria-live="polite">
        <h3 className="tw-text-[1.9rem] tw-leading-tight">Dafür haben wir gerade keinen passenden Duft.</h3>
        <p className="tw-mt-3 tw-text-[1.05rem] tw-text-creme/85">
          {ergebnis.ausgeschlossen > 0
            ? 'Jeder unserer Düfte enthält etwas, das du nicht magst – oder liegt über deinem Budget. Nimm eine Abneigung zurück, dann zeigen wir dir, was am nächsten kommt.'
            : 'Erzähl uns etwas mehr: Welche Art von Duft gefällt dir?'}
        </p>
        {ergebnis.hinweise?.length > 0 && <ul className="tw-mt-4 tw-list-none tw-p-0 tw-text-[0.95rem] tw-text-grau">{ergebnis.hinweise.map((h) => <li key={h}>{h}</li>)}</ul>}
        <div className="tw-mt-7 tw-flex tw-flex-wrap tw-gap-x-6 tw-gap-y-3">
          <button type="button" onClick={onZurueck} className="tw-inline-flex tw-min-h-[52px] tw-items-center tw-border tw-border-gold tw-px-7 tw-text-[0.95rem] tw-text-gold2 hover:tw-bg-gold hover:tw-text-nacht">Antwort ändern</button>
          {discovery && <a href={discovery} className="tw-inline-flex tw-min-h-[52px] tw-items-center tw-text-[0.95rem] tw-underline tw-decoration-gold/60 tw-underline-offset-4">Probierset ansehen</a>}
        </div>
      </motion.div>
    );
  }
  const naeher = ergebnis.annaeherung === true;
  const begruendung = top.recommendation_explanation || top.warum;
  return (
    <motion.div key={`ergebnis-${top.product_id}-${justiert}`} initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.3 }} aria-live="polite">
      <p className="tw-text-[0.85rem] tw-uppercase tw-tracking-[0.14em] tw-text-gold">
        {naeher ? 'Am nächsten an deinem Wunsch' : 'Wir haben einen Duft gefunden, der gut zu dir passt'}
      </p>
      <div className="tw-mt-5 tw-grid tw-gap-6 md:tw-grid-cols-[5fr_6fr] md:tw-gap-12">
        <a href={top.url} className="tw-relative tw-block tw-aspect-square tw-overflow-hidden tw-rounded-[3px] tw-border tw-border-gold/40 tw-bg-nacht2">
          {(top.bild || top.bild_klein) && <img src={top.bild || top.bild_klein} alt={top.name} className="tw-h-full tw-w-full tw-object-cover" />}
        </a>
        <div className="tw-flex tw-min-w-0 tw-flex-col tw-justify-center">
          {top.stufe?.text && <span className="tw-inline-flex tw-w-fit tw-rounded-full tw-border tw-border-gold/50 tw-px-3 tw-py-1 tw-text-[0.85rem] tw-text-gold2">{top.stufe.text}</span>}
          <h3 className="azb-gold-text tw-mt-3 tw-text-[2.6rem] tw-leading-[1.02] md:tw-text-[3.6rem]">{top.name}</h3>
          <p className="tw-mt-2 tw-text-[1rem] tw-text-creme/80">
            {[top.familie, top.preis_ab_text && `ab ${top.preis_ab_text}`].filter(Boolean).join(' · ')}
          </p>
          {top.fragrance_character && <p className="tw-mt-4 tw-font-serif tw-text-[1.2rem] tw-italic tw-leading-snug">{top.fragrance_character}</p>}
          {begruendung && (
            <div className="tw-mt-5 tw-border-l-2 tw-border-gold/60 tw-pl-4">
              <p className="tw-text-[0.85rem] tw-uppercase tw-tracking-[0.12em] tw-text-grau">Warum wir ihn empfehlen</p>
              <p className="tw-mt-1 tw-text-[1.02rem] tw-leading-relaxed tw-text-creme/90">{begruendung}</p>
            </div>
          )}
          {naeher && top.possible_conflicts?.length > 0 && (
            <p className="tw-mt-4 tw-text-[0.95rem] tw-text-creme/80">
              <span className="tw-text-gold2">Was abweicht:</span> {top.possible_conflicts.slice(0, 2).join(' · ')}. Mit „Noch nicht ganz?“ unten kannst du nachjustieren.
            </p>
          )}
          <div className="tw-mt-6 tw-flex tw-flex-wrap tw-items-center tw-gap-3">
            <a href={top.url} className="tw-inline-flex tw-min-h-[52px] tw-items-center tw-bg-gold tw-px-7 tw-text-[0.95rem] tw-font-medium tw-text-nacht hover:tw-bg-gold2">Duft ansehen</a>
            {top.probe && (
              <a href={top.probe.url} className="tw-inline-flex tw-min-h-[52px] tw-items-center tw-border tw-border-gold tw-px-6 tw-text-[0.95rem] tw-text-gold2 hover:tw-bg-gold hover:tw-text-nacht">
                Erst 10 ml testen · {top.probe.text}{top.probe.grundpreis ? <span className="tw-ml-1.5 tw-text-[0.8rem] tw-opacity-75">({top.probe.grundpreis})</span> : null}
              </a>
            )}
          </div>
        </div>
      </div>

      {alt.length > 0 && (
        <div className="tw-mt-10 tw-grid tw-gap-3 md:tw-grid-cols-2">
          {alt.map((a) => (
            <a key={a.product_id} href={a.url} className="azb-karte tw-flex tw-gap-4 tw-rounded-[3px] tw-border tw-border-creme/15 tw-p-3 hover:tw-border-gold/50">
              <span className="tw-h-24 tw-w-20 tw-shrink-0 tw-overflow-hidden tw-bg-nacht2">
                {(a.bild_klein || a.bild) && <img src={a.bild_klein || a.bild} alt="" loading="lazy" className="tw-h-full tw-w-full tw-object-cover" />}
              </span>
              <span className="tw-min-w-0">
                <span className="tw-block tw-font-serif tw-text-[1.35rem] tw-text-creme">{a.name}</span>
                <span className="tw-mt-1 tw-block tw-text-[0.95rem] tw-text-creme/80">{a.unterschied}</span>
                {a.preis_ab_text && <span className="tw-mt-1 tw-block tw-text-[0.85rem] tw-text-grau">ab {a.preis_ab_text}</span>}
              </span>
            </a>
          ))}
        </div>
      )}

      <div className="tw-mt-10">
        <p className="tw-text-[1rem] tw-text-creme/90">Noch nicht ganz? Sag uns, in welche Richtung:</p>
        <div className="tw-mt-3 tw-flex tw-flex-wrap tw-gap-2">
          {NACHJUSTIEREN.map((n) => (
            <button key={n.id} type="button" onClick={() => onJustieren(n.id)} onPointerMove={zeigerFolgen}
              className="azb-chip tw-min-h-[44px] tw-rounded-full tw-px-4 tw-text-[0.95rem]">
              {n.label}
            </button>
          ))}
        </div>
      </div>
      {ergebnis.hinweise?.length > 0 && <ul className="tw-mt-6 tw-list-none tw-p-0 tw-text-[0.9rem] tw-text-grau">{ergebnis.hinweise.map((h) => <li key={h}>{h}</li>)}</ul>}
      <div className="tw-mt-8 tw-flex tw-flex-wrap tw-gap-x-6 tw-gap-y-2 tw-text-[0.9rem] tw-text-grau">
        {discovery && <a href={discovery} className="tw-underline tw-decoration-gold/50 tw-underline-offset-4 hover:tw-text-gold2">Lieber erst fünf Düfte testen: Probierset</a>}
        <button type="button" onClick={onNeu} className="hover:tw-text-gold2">Von vorn beginnen</button>
      </div>
    </motion.div>
  );
}

export default function Berater({ produkte, kicker, heading, discovery, api }) {
  const auto = useMemo(() => jahreszeit(), []);
  const profile = useMemo(() => produkte.map(produktProfil).filter((p) => p.id && p.name), [produkte]);
  const start = { saison: auto };
  // verlauf: alle bisherigen Zustände (für „Zurück“); jeder Zustand speichert die vollständige Eingabe.
  const [verlauf, setVerlauf] = useState([{ eingabe: start, gefragt: [] }]);
  const [ergebnis, setErgebnis] = useState(null);
  const [laedt, setLaedt] = useState(false);
  const [justiert, setJustiert] = useState(0);
  const anfrage = useRef(0);
  const oben = useRef(null);
  const zustand = verlauf[verlauf.length - 1];
  const frage = useMemo(() => (ergebnis || laedt ? null : naechsteFrage(profile, zustand)), [profile, zustand, ergebnis, laedt]);

  useEffect(() => {
    const el = oben.current;
    if (el && el.getBoundingClientRect().top < 0) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }, [verlauf.length, ergebnis, justiert]);

  async function auswerten(eingabe) {
    const nr = ++anfrage.current;
    setLaedt(true);
    let e = null;
    if (api) {
      try {
        const r = await fetch(api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(eingabe), signal: AbortSignal.timeout(API_TIMEOUT_MS) });
        if (r.ok) e = await r.json();
      } catch { e = null; }
    }
    // Server mit altem Stand (ohne Einstufung/Begründung) → lieber die neue Engine im Browser
    const altesFormat = e && Array.isArray(e.empfehlungen) && e.empfehlungen.length > 0 && !e.empfehlungen[0].stufe;
    if (!e || !Array.isArray(e.empfehlungen) || altesFormat) e = berateLokal(eingabe, produkte, api ? (altesFormat ? 'server_alt' : 'server_nicht_erreichbar') : 'lokal');
    if (nr !== anfrage.current) return;
    setErgebnis(e);
    setLaedt(false);
  }

  // Duftart schon im Hero gewählt (snippets/azizam-hero-wahl.liquid): erste Frage überspringen, „Zurück“ führt zu ihr.
  // Klick vor dem Laden des Beraters: Wert liegt in window.azizamDuftart; danach kommt das Ereignis.
  useEffect(() => {
    const uebernehmen = () => {
      const id = window.azizamDuftart;
      window.azizamDuftart = null;
      if (!FRAGEN.stil.optionen.some((o) => o.id === id)) return;
      anfrage.current += 1;
      setErgebnis(null);
      setLaedt(false);
      setVerlauf([{ eingabe: start, gefragt: [] }, { eingabe: antwortUebernehmen(start, 'stil', id), gefragt: ['stil'] }]);
    };
    uebernehmen();
    window.addEventListener('azizam:duftart', uebernehmen);
    return () => window.removeEventListener('azizam:duftart', uebernehmen);
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  // Keine weitere Frage nötig → Ergebnis holen
  useEffect(() => {
    if (!frage && !ergebnis && !laedt) auswerten(zustand.eingabe);
  }, [frage, ergebnis, laedt]); // eslint-disable-line react-hooks/exhaustive-deps

  const antworten = (antwort, text) => {
    const eingabe = antwortUebernehmen(zustand.eingabe, frage.id, antwort, { ...(frage.extra || {}), ...(text ? { freitext: text } : {}) });
    setVerlauf((v) => [...v, { eingabe, gefragt: [...zustand.gefragt, frage.id] }]);
  };
  const zurueck = () => { anfrage.current += 1; setErgebnis(null); setLaedt(false); setVerlauf((v) => (v.length > 1 ? v.slice(0, -1) : v)); };
  const neu = () => { anfrage.current += 1; setErgebnis(null); setLaedt(false); setVerlauf([{ eingabe: start, gefragt: [] }]); };

  // Nachjustieren: Profil anpassen und im Browser neu rechnen – alle Antworten bleiben erhalten.
  const justieren = (art) => {
    const shown = ergebnis.empfehlungen.map((x) => x.product_id);
    const bezug = profile.find((p) => p.id === shown[0]);
    const vorher = zustand.eingabe;
    const eingabe = art === 'andere' ? { ...vorher, ohne: [...new Set([...(vorher.ohne || []), ...shown])] } : anpassen(vorher, art, bezug);
    setVerlauf((v) => [...v, { eingabe, gefragt: zustand.gefragt }]);
    const e = berateLokal(eingabe, produkte, 'nachjustiert');
    setErgebnis(e);
    setJustiert((n) => n + 1);
  };

  const saison = zustand.eingabe.saison;
  return (
    <MotionConfig reducedMotion="user">
      <div ref={oben} className="tw-mx-auto tw-w-full tw-max-w-[1180px] tw-scroll-mt-24 tw-px-4 tw-py-16 md:tw-px-10 md:tw-py-24">
        <header className="tw-flex tw-flex-col tw-gap-4 md:tw-flex-row md:tw-items-end md:tw-justify-between">
          <div>
            {kicker && <p className="tw-text-[0.85rem] tw-uppercase tw-tracking-[0.14em] tw-text-gold">{kicker}</p>}
            {heading && <h2 className="tw-mt-2 tw-text-[2.2rem] tw-leading-[1.05] md:tw-text-[3rem]">{heading}</h2>}
          </div>
          <label className="tw-flex tw-items-center tw-gap-2 tw-text-[0.9rem] tw-text-grau">
            Für
            <select value={saison} onChange={(e) => { const s = e.target.value; setVerlauf((v) => [...v.slice(0, -1), { ...zustand, eingabe: { ...zustand.eingabe, saison: s } }]); if (ergebnis) setErgebnis(berateLokal({ ...zustand.eingabe, saison: s }, produkte, 'nachjustiert')); }}
              className="azb-auswahl tw-min-h-[40px] tw-rounded-full tw-py-1.5 tw-pl-4 tw-pr-9 tw-text-[0.92rem]">
              {JAHRESZEITEN.map((j) => <option key={j} value={j}>{j === auto ? `${j} (jetzt)` : j}</option>)}
            </select>
          </label>
        </header>

        <div className="tw-mt-8 md:tw-mt-10">
          {!ergebnis && !laedt && frage && <Fortschritt anzahl={zustand.gefragt.length} fastFertig={frage.id === 'abneigung' || frage.id === 'unterscheidung'} />}
          <div className="tw-mt-6">
            <AnimatePresence mode="wait">
              {laedt ? <Laden key="laden" />
                : ergebnis ? <Ergebnis key="ergebnis" ergebnis={ergebnis} discovery={discovery} onJustieren={justieren} onNeu={neu} onZurueck={zurueck} justiert={justiert} />
                  : frage ? <Frage key={`${frage.id}-${verlauf.length}`} frage={frage} onAntwort={antworten} onZurueck={zurueck} kannZurueck={verlauf.length > 1} fokus={verlauf.length > 1} />
                    : null}
            </AnimatePresence>
          </div>
        </div>
      </div>
    </MotionConfig>
  );
}
