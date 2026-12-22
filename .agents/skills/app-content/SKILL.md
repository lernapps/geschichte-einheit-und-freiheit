---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

Explainer "Einheit und Freiheit: Von 1815 bis zum Kaiserreich" (Epic Geschichte, Issue lernapps/apps#517). Strang
`geschichte/revolutionen`, Sprachen Deutsch (Ausgangssprache) und Englisch (vollständige Übersetzung). Kapitel 1–4 sind
gebaut (Kapitel 4 „Gleiche Rechte für alle?“: Frauenbewegung, Juden im 19. Jahrhundert).

## Curriculum

Sekundarstufe I, Geschichte; in Titeln und Texten steht keine Klassenstufe (die Themen liegen je Bundesland in
verschiedenen Jahren). Maßgeblich ist die Lernlandkarte https://lernapps.net/apps/map/geschichte.json (Strang
`revolutionen`); die Lehrpläne HE, BY, NW dienen der Orientierung (`.vibe/research-geschichte.md` in lernapps/apps).
Gemeinsame Regeln des Epics: Branch `vorgaben` dieses Repos, `konzepte/epic/regeln.md`; sie gehen dem Issue-Text vor.

## Competencies

Je Kompetenz eine Seite (`src/<kapitel>/<seite>.yaml`, Kompetenz-ID in `competencies`).

- **Kapitel `ordnung-oder-freiheit`:** `wiener-kongress` (Wiener Kongress, Deutscher Bund), `nationalbewegung`,
  `liberalismus-und-nationalismus`, `restauration`, `hambacher-fest`. Startseite `start` (Wiederholung
  `geschichte/napoleon`, `geschichte/ende-des-reiches-1806`).
- **Kapitel `revolution-1848`:** `revolution-1848`, `paulskirche`, `scheitern-1848`. Startseite `start` (Wiederholung
  `geschichte/was-ist-eine-revolution`).
- **Kapitel `kaiserreich`:** `reichsgruendung-1871`, `verfassung-des-kaiserreichs`, `obrigkeitsstaat-und-militarismus`,
  `bismarcks-sozialpolitik`. Startseite `start` (Wiederholung `geschichte/konstitutionelle-monarchie`,
  `geschichte/antworten-auf-die-soziale-frage`, `geschichte/sozialismus-und-kommunismus`).
- **Kapitel `gleiche-rechte`:** `frauenbewegung`, `juden-im-19-jahrhundert`. Startseite `start` (Wiederholung
  `geschichte/menschenrechte-1789`, `geschichte/juden-im-mittelalter`; Leitfrage „Freiheit für wen?“).
- Die „Ich kann …“-Sätze stehen in der Lernlandkarte; die Startseiten nennen sie. Übungs-IDs beginnen mit `k1-`,
  `k2-`, `k3-`, `k4-` und dem Seitenkürzel (zum Beispiel `k1-hf-urteil`).
- Nicht hier: Napoleon (#515), Soziale Frage (#516); dort geübt, hier wiederholt.

## Content structure

- Jede Seite: Abschnitt `einstieg` (Ziel „Das kannst du danach …“, kurze Szene), `erklaerung` (Text, Tabelle, Karte,
  Bild), `uebung` (mindestens vier Übungen, steigend: erkennen, anwenden, begründen). Die Seiten `hambacher-fest`,
  `scheitern-1848`, `bismarcks-sozialpolitik` haben `uebung` mit Urteil zur Leitfrage; `hambacher-fest` zusätzlich
  `folgen` (Gegenwartsbezug: Fahne, Hymne), `reichsgruendung-1871` zusätzlich `quelle`.
- Jedes Kapitel beginnt auf `start` mit der Leitfrage (Text, fett) und dem Zeitstrahl (`ZeitstrahlAnzeige`); höchstens
  zwei Übungen, kein neuer Stoff. In Kapitel 4 ist eine davon eine Ordnen-Aufgabe zum Zeitstrahl, und ein Satz weist
  darauf hin, dass das Kapitel von Judenhass handelt. Das Urteil am Kapitelende beantwortet die Leitfrage.
- Am Ende jeder Erklärung steht eine Box `note` „Merke“. Text je Seite möglichst um 400 Wörter (ohne Übungen); wird eine Seite deutlich länger, woanders kürzen oder Absätze klarer teilen.

## Terminology

- Anrede „du“ (Deutsch, einfache Sprache), „you“ (Englisch, Key Stage 3). Fachwörter beim ersten Vorkommen auf jeder
  Seite kurz erklärt. Begriffe: Einheit (ein gemeinsamer Staat), Freiheit (Grundrechte, Mitbestimmung), Nation,
  Liberalismus, Nationalismus, Restauration, Obrigkeitsstaat, Militarismus. Einheit/Freiheit immer in dieser Reihenfolge.
- Glossar: `definition` nur einmal je Begriff in der App (zurzeit `Liberalismus`, `Nationalismus`).
- Jahreszahlen: „1815“, „18. Januar 1871“, „19. Jahrhundert“. Englisch: gleiche Zahlen ohne „AD“.
- In Flow-Maps `{ de: …, en: … }` Texte mit „, “ oder „: “ in Anführungszeichen.

## Sprache

- Wolf Schneider: kurze Sätze, starke Verben, konkrete Wörter. Verständlichkeit und Konsistenz gehen vor Kürze.
- Zusammenhänge ausschreiben (weil, deshalb, trotzdem). Für jede beteiligte Gruppe: Lage, Ziele, Antrieb.
- Ein Gedanke je Absatz. Vor Tabellen, Karten, Schaubildern und Waage steht die Frage, die sie beantworten.
- „Darstellung“ steht nur neben einer Quelle. Interne Notizen („ungeprüft“) gehören in Nachweis und PR.
- Heißt überall gleich: „Heer und Beamte“, „Sozialdemokraten“, englisch „student association“ für Burschenschaft.

## Exercise patterns

Blöcke der Plattform, keine eigene Übungskomponente.

- **Begriff erkennen:** `single-choice`, vier Optionen gleicher Länge, falsche Optionen sind typische Fehlvorstellungen
  (Beispiel `src/ordnung-oder-freiheit/nationalbewegung.yaml`, `k1-nb-nation`).
- **Zuordnen:** `matching` mit Begriff → Bedeutung, rechte Seiten verschieden (`k1-wk-ideen`).
- **Ablauf:** `ordering` **ohne Ziffern in den Optionen** (`k3-rg-folge`); Jahre stehen in der Rückmeldung.
- **Quelle einordnen:** Quellenkärtchen (`table` mit `rowHeaders`: Was? Wer? Wann? Für wen? Warum? Überrest oder
  Tradition?) plus Frage (`k3-rg-bild`, `k1-hf-quelle`).
- **Urteil:** `single-choice` zur Leitfrage am Kapitelende mit vier glaubhaften Urteilen (`k1-hf-urteil`,
  `k2-sc-urteil`, `k3-sp-urteil`).
- Prüffrage (Nachtrag 3 der Epic-Regeln): Kann ein Kind die Übung ohne das Thema der Seite lösen (Sprachgefühl,
  Signalwörter, einzige lange Option, absurde Ablenker)? Dann umbauen.

## Figures

- **Zeitstrahl** `ZeitstrahlAnzeige` (G-01, Vorlage aus dem Branch `vorgaben`, Stand c31b72d; `texte.ausschnitt` setzen), Maßstab
  `gross`, Name des Abschnitts kurz halten (das Etikett darf bei 360 px nicht überlaufen).
- **Karte** `KarteAnzeige` (G-02, Kopie aus geschichte-griechenland, Commit fd1543a) mit `src/data/deutschland-grundkarte.yaml`
  (Natural Earth, gemeinfrei, 4,5–24,5° O, 44,5–56,5° N; hier angelegt), `deutschland-gebiete.yaml` (eigene grobe
  Zeichnung, Näherung), `deutschland-orte.yaml`. Stände: Bund 1815, Hambach 1832, klein-/großdeutsch 1849,
  Norddeutscher Bund 1867 und Reich 1871.
- **Schaubild** `SchaubildAnzeige` (G-03, Kopie aus geschichte-absolutismus, Commit 7d5f5a6) für die Verfassung 1871 in
  `kaiserreich/verfassung-des-kaiserreichs.yaml`.
- **Waage „Einheit – Freiheit“:** `labelled-figure` mit `images/waage-1.svg`, `waage-2.svg`, `waage-3.svg` (eigene
  Zeichnung, CC0-1.0), Text nur in den Labels. Kapitel 1 beide Schalen leer, Kapitel 2 nur gestrichelte Umrisse
  (Pläne, aus denen nichts wurde), Kapitel 3 Einheit schwer, Freiheit leicht. Kapitel 4 (`waage-4.svg`, am Ende von `juden-im-19-jahrhundert`) stellt die
  dritte Frage „Freiheit für wen?“; zwei gestrichelte Kreise stehen für Frauen und Juden.
- **Kapitel 4, Originale:** Porträts Louise Otto-Peters, Hedwig Dohm, Gabriel Riesser; Titelseite der „Frauen-Zeitung“
  (CC BY-SA 4.0, Urheber nennen); Neue Synagoge Berlin 1878; Titelblatt von Nadyrs offenem Brief. Wortlaute nur aus
  `bilder/geschichte-einheit-und-freiheit/texte.yaml` (Branch `vorgaben`), Englisch als eigene Übersetzung im `work`
  gekennzeichnet. Judenfeindliche Quellen (Treitschke) mit Einordnung davor, Quellenkärtchen und direkt daneben einer
  jüdischen Stimme. Keine Rollenspiel-Übungen. Riesser war Jurist, als Anwalt wurde er nicht zugelassen.
- **Fahne** `images/fahne-schwarz-rot-gold.svg` (eigene Zeichnung). **Historische Personen und Ereignisse nur im Original** (Nachtrag 4):
  Hambacher Fest, Paulskirche, Werner-Fassungen der Kaiserproklamation, Bismarck, Hauptmann von Köpenick kommen als `figure`
  mit Nachweis aus `vorgaben/bilder/` (Bilder-Session); bis zur Lieferung stehen dort nur Text und Kärtchen. Gezeichnete
  Figuren als historische Personen sind nicht erlaubt; eigene SVG nur für Waage, Schaubild, Karte, Zeitstrahl, erfundene Figuren.
- Jedes Bild: `alt` beschreibt, `caption` sagt, worauf man achtet; `source` und `licence` (CC0-1.0, eigene Zeichnung).

## Komponenten

Die Seite, auf der eine Komponente zum ersten Mal vorkommt, hat eine kleine Szene: was man sieht, was man bedienen
kann. Spätere Seiten nennen nur die Aufgabe. Ein neues Element (Knöpfe, Randmarke, gestrichelter Umriss) wird dort
erklärt, wo es zuerst erscheint. Nichts zeigen, was die Seite nicht braucht (Orte, Verben, Legendeneinträge).

| Name | Einführung | Bedienung | Begriffe | Beschriftungen |
|---|---|---|---|---|
| Zeitstrahl (`ZeitstrahlAnzeige`) | `ordnung-oder-freiheit/start` | keine, nur ansehen | Balken, Ausschnitt, Ereignis | „Maßstab: großer Zeitstrahl“, „Ausschnitt“, „Eingetragen:“, „Davor schon eingetragen:“; Ereignisnamen ohne unerklärte Fachwörter |
| Karte (`KarteAnzeige`) | `ordnung-oder-freiheit/wiener-kongress`; Knöpfe auf `revolution-1848/paulskirche`, Randmarke auf `kaiserreich/reichsgruendung-1871` | zwei Stände: Knopf über der Karte antippen (Pfeiltasten) | Gebiet, Farbe und Muster, Punkt = Ort, Liste, Stand | „Stand der Karte“, „Gebiete:“, „Orte:“, „neu dabei“ (dicker Rand, nur bei zeitlicher Folge) |
| Schaubild (`SchaubildAnzeige`) | `kaiserreich/verfassung-des-kaiserreichs` | keine, nur ansehen | Kasten, Pfeil, Legende | „Schaubild: …“, „Die Pfeile als Sätze:“, „Volk“, „Amt“, „Versammlung“, „Herrscher“ |
| Waage (`labelled-figure`, `waage-*.svg`) | `ordnung-oder-freiheit/hambacher-fest`; gestrichelte Umrisse auf `revolution-1848/scheitern-1848`, Kreise auf `gleiche-rechte/juden-im-19-jahrhundert` | keine, nur ansehen | Schale, Stein | „Die Waage „Einheit – Freiheit“ …“, E = Einheit, F = Freiheit |
| Quellenkärtchen (`table`) | `ordnung-oder-freiheit/hambacher-fest` | keine, nur lesen | Quelle, Überrest, Tradition (auf jeder Seite erklärt) | „Was?“, „Wer?“, „Wann?“, „Für wen?“, „Warum?“, „Überrest oder Tradition?“ |

- Karte: Stehen zwei Lösungen nebeneinander (keine Zeitfolge), steht der größere Stand zuerst, damit nichts als „neu“
  markiert wird. Am Handy stehen keine Ortsnamen in der Karte: höchstens die Orte eintragen, die der Text braucht.
- Schaubild: Kastenzeilen höchstens etwa 25 Zeichen, sonst laufen sie am Desktop über; Pfeile nicht kreuzen.

## Sources

- Lernlandkarte (Kompetenzen, „Ich kann“); Vorgaben im Branch `vorgaben`. Wikipedia und Klexikon dürfen zur Prüfung
  der Fakten gelesen werden (Freigabe des Menschen).
- Zitate: „Lied der Deutschen“, 3. Strophe (Hoffmann von Fallersleben, 1841, gemeinfrei); Bismarcks Rede 1862
  (Wortlaut sinngemäß überliefert). Das Hambacher Fest ist als **Nacherzählung in eigenen Worten** wiedergegeben.
- Historische Personen und Ereignisse nur als Originalbilder (`src/images/`, mit `source`, `author`, `licence`).
- Nicht übernommen: Schulbuchseiten, Atlasseiten.

## Adding a chapter or round

1. Kompetenzen des Kapitels aus der Lernlandkarte (`geschichte.json`, Strang `revolutionen`) lesen; Reihenfolge nach `requires`.
2. Ordner `src/<kapitel>/` mit `chapter.yaml` (`pages`) anlegen, Kapitel in `chapters` von `src/app.yaml` eintragen.
3. `start.yaml` mit Wiederholung (`recap`), Leitfrage und `ZeitstrahlAnzeige`; je Kompetenz eine Seite mit
   `competencies`.
4. Übungen nach den Mustern oben; am Kapitelende Urteil und offene Aufgabe zu Lage und Motiven, mit der zweiten
   Frage „Was hätte sich von außen ändern müssen …?“.
5. Menschen sprechen nur mit Worten aus Quellen, erfundene Figuren mit Marke „erfunden“.
6. `npx vp check --fix`, `npx vp build`, `npx --no -- lernapps check`, Commit auf dem Branch des Plans, Vorschau-PR.

## Rules learned from mistakes

- Die richtige Option einer Einfachwahl steht an wechselnden Stellen: Die App mischt nicht.
- Wo mehrere Gruppen mit eigenen Interessen handeln, endet das Kapitel mit einer offenen Aufgabe zu Lage und Motiven,
  mit Musterantwort und Quellverweisen. Sie verlangt `scope` in `src/app.yaml` und auf jeder Seite.

- Das Etikett des Zeitstrahl-Abschnitts (`abschnitt.name`) kurz halten (ein bis zwei Wörter, „Reich“, „1848/49“): Lange
  Namen laufen bei 360 px über die Seite hinaus (Regel `usable-at-360px`).
- In `matching` müssen die rechten Einträge verschieden sein (der Build lehnt doppelte ab).
- Fahnen im Kaiserreich sind Schwarz-Weiß-Rot, nicht Schwarz-Rot-Gold (Gold gehört zur Nationalbewegung und zu 1848/49).
- Falsche Optionen gleich lang und als typische Fehlvorstellungen schreiben; Wahr/Falsch ohne Signalwörter wie „ganz“, „völlig“.
- Eine Übung zielt nur auf einen Fehler, den die Seite (oder ihre Wiederholung) vorher erklärt hat.
