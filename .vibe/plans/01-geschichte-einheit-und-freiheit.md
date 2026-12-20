---
# Read by the hooks, the review, the evals. Schema: @lernapps/tooling/guidance/plan-front-matter.v1.schema.json
# Written by `lernapps plan` and the hooks: never change a key or a value by hand.
archetype: explainer
phase: commit
prePushFailures: 2
failedChecks: { app-content-guide: 2, checks-pass: 2, usable-at-360px: 2 }
---

# Plan: geschichte-einheit-und-freiheit, first version

<!--
For you, the assistant. The process is in AGENTS.md; this plan holds the method.
- You write only below Goal, Key decisions, Notes, Answers, Entry draft, Content method and Retrospective, in the
  creator's language. Delete the comment of a section once the section is filled.
- Work on the branch `work`, locally: push nothing before Commit.
-->

*Started 2026-12-20. Explore, Plan, Code, Commit.*

## Goal

Lernende (Sek I) erklären, wie aus dem Wunsch nach Einheit und Freiheit nach 1815 erst eine gescheiterte Revolution (1848/49) und dann das Kaiserreich von 1871 wurde, und beurteilen, was damals erreicht wurde. Auftrag: Issue lernapps/apps#517, Kapitel 1–3 (Kapitel 4 folgt als Inkrement).

## Key decisions

- Archetyp `explainer`, Strang `geschichte/revolutionen`, Sprachen de + en. Grund: Seiten mit Erklärung und Übungen; Auftrag des Orchestrators (Epic lernapps/apps#546).
- Komponenten nur zur Anzeige: G-01 ZeitstrahlAnzeige, G-02 KarteAnzeige, G-03 SchaubildAnzeige (Kopien aus Branch `vorgaben`), dazu neue Grundkarte Deutschland (`src/data/deutschland-grundkarte.yaml`). Waagebild „Einheit – Freiheit“ als `labelled-figure` (eigenes SVG).
- Keine Selbsteinschätzung in dieser Runde: Kapitel 4 fehlt noch; sie kommt, wenn der Explainer vollständig ist (Entscheidung beim Auftraggeber offen).
- Vorschau (Pages) kann bei privatem Repo fehlen (Regeln des Epics); das hält den PR nicht auf.
- Kein `scope` in `src/app.yaml`: die App hat keine `open-task` und folgt keinem eigenen Material des Erstellers.
- Rückfragen an den Menschen entfallen: Der Orchestrator ist Auftraggeber, die Vorgaben stehen im Branch `vorgaben`; die Checkpoints gehen als Meldung an ihn, ohne zu warten.

## Notes

- Strang `geschichte/revolutionen`. Kompetenzen Kapitel 1: wiener-kongress, nationalbewegung, liberalismus-und-nationalismus, restauration, hambacher-fest. Kapitel 2: revolution-1848, paulskirche, scheitern-1848. Kapitel 3: reichsgruendung-1871, verfassung-des-kaiserreichs, obrigkeitsstaat-und-militarismus, bismarcks-sozialpolitik.
- Wiederholungen (recap) am Kapitelanfang: K1 napoleon, ende-des-reiches-1806; K2 was-ist-eine-revolution; K3 konstitutionelle-monarchie, antworten-auf-die-soziale-frage, sozialismus-und-kommunismus.
- Didaktik: Leitfrage und Urteil je Kapitel, Zeitstrahl am Kapitelanfang, Karte im Wandel (Deutscher Bund, Paulskirche, Kaiserreich), Waagebild je Kapitel neu gewichtet, Quellenkärtchen, Quelle und Darstellung getrennt.
- Nicht dabei: Napoleon (#515), Soziale Frage (#516), Kapitel 4 (Frauen, Juden).
- Quellen/Bilder: Wikimedia Commons ist von hier oft gesperrt; eigene SVG als Zeichnung/Nachzeichnung gekennzeichnet. Historische Karten selbst gezeichnet (grob) auf Natural-Earth-Küsten.
- Prüfläufe (Sub-Agenten): Lernende (alle Seiten, de+en) und Fach (mit Wikipedia/Klexikon). Behoben: Bundesrat-Pfeil, Pfalz auf der Karte, Zahlen (Paulskirche, 39 Staaten, Hambach-Teilnehmer), „Zensur“ im Kaiserreich, englische Rückmeldungen, zu leicht erratbare Übungen (längste richtige Option, Signalwörter). Offen: einzelne Fachwörter nicht überall erklärt; Lernenden-Prüfer nach dem Umbau der Übungen nicht erneut gelaufen; Karte grob.
- Ungeprüft: alle Fakten sind aus dem Fachwissen und der Lernlandkarte, Belege stehen im PR.
- Seiten je Kapitel: siehe „Content method“. Pro Kompetenz eine Seite, je Kapitel eine Startseite mit Wiederholung (recap), Zeitstrahl und Leitfrage.
- Wege: Ordnen (Ereignisse), Zuordnen (Begriffe, Maßnahmen), Quelle lesen mit Kärtchen (Lied der Deutschen, Kaiserproklamation), Urteil mit Waage. Fehlvorstellungen: Einheit = Freiheit, groß-/kleindeutsch, Kaiserreich als Demokratie, Hambach = Revolution.
- Umfang: drin Kapitel 1–3 (zwölf Bausteine), Deutsch und Englisch; draußen Napoleon (#515), Soziale Frage (#516), Kapitel 4 (Frauen, Juden). Kein `scope` (keine offenen Aufgaben).
- Quellen geöffnet: nur Lernlandkarte (geschichte.json) und Vorgaben im Branch vorgaben; Wikimedia/Fachliteratur nicht geöffnet (Zugriff), Fakten ungeprüft.

## Explore

<!--
- Find out what the app teaches, for whom, how much and how it looks. Ask; write no code, run no `create`.
- An answer counts only in the creator's words under "Answers". At most 2 questions per message, one topic each.
-->

### Tasks

- [x] Check the start: the folder `.agents/skills/lernapps-app` exists (else stop and tell the creator that the folder
      was not started with `init`), and `git branch --show-current` prints `work` (else `git switch -c work`).
- [x] Load skill `lernapps-app`. Tell the creator in two sentences what a lernapps app is and where it will live,
      and that you do the technical part (GitHub) at the end.
- [x] Interview: ask the topics "Goal" and "Learners" of "Answers".
- [x] Load skill `lernapps-map-assignment` and do what it says: the map's competencies under "Notes", or its
      assignment. A subject without a map: skip this task and say so.
- [x] Load skill `lernapps-exercise-patterns` and read its reference for the subject. Note under "Notes" how learners
      will practise what the goal names.
- [x] Choose the archetype as skill `lernapps-app` says. Write it and its reason under "Key decisions".
- [x] Run `npx --no -- lernapps skills --archetype <name>` with the chosen archetype. It installs the archetype's
      skills and adds the archetype's tasks to this plan.
- [x] Load skill `lernapps-explainer-design`. An explainer has the look of the runtime: write "fixed by the
      archetype" under the topic "Look and feel" of "Answers".
- [x] Interview: ask every other topic of "Answers", in order. Leave out only a topic that an answer of the creator
      already covers, and note which answer. A topic nobody answered is asked once before you write an assumption
      with "(guess)".
- [x] Load skill `lernapps-content-research` and research as it says. Write under "Notes": the strand or subject, the
      competencies by chapter with their ids, the sources you opened.
- [x] Write under "Notes" which competency goes on which page and which pages form a chapter, as "Map the content" of
      skill `lernapps-explainer-design` says. Per page, name the prerequisites the app does not practise.
- [x] Write under "Notes", one line per competency: how learners get there (they derive it, they do not only read it
      off), and which misconception the feedback catches.
- [x] Write under "Notes" the scope: what is in, what is out and why, the data range (for example "all main-group
      elements", never a silent "1–20"), the languages.
- [x] **Checkpoint:** research. Show in plain words: the strand or why none, the competencies by chapter, the didactic
      approach, the scope, every "(guess)", the sources and what is unchecked, the archetype and its reason. Stop and
      wait. Changes: change them, then ask again.
      Creator: Ich gebe plan done frei, mach weiter

### Answers

- Goal: aus Issue lernapps/apps#517 (Leitidee: Einheit und Freiheit 1815 bis Kaiserreich).
- Learners: Sek I, Klassenstufe 7–8; keine Stufe in Texten (Regeln des Epics).
- Look and feel: fixed by the archetype.
<!-- The interview: per topic the creator's answer, in their words. Keep the topics. -->

- Goal: what learners do in the app, what they learn.
- Learners: subject, school year, prior knowledge.
- Model and focus: an app of the catalog (https://lernapps.net/apps/llms.txt) as model; what matters most (exercises,
  visualisations, game feel).
- Hurdles: misconceptions and mistakes of the learners; the creator's examples and experiments.
- Content: who writes it (creator, you, from sources); own material (worksheets, tests).
- Amount: how much content in the first version; what comes later.
- Languages: German only, or German and English. Never English only.
- Look and feel: calm like a worksheet, or like a game (colours, praise, effects); dark mode.
- Terms: the creator's words for the main things in the app, used everywhere.
- Finding the app: what teachers and parents would search for.

## Plan

<!--
- Map the confirmed content onto the archetype. No new content questions: a gap in the content goes back to Explore.
- The creator confirms the plan in one read.
-->

### Tasks

- [x] Map the content as "Map the content" of skill `lernapps-explainer-design` says, and write the result under
      "Content method".
- [x] Choose a pattern per competency as skill `lernapps-exercise-patterns` says, and add it to "Content method".
- [x] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [x] Add the tasks of Code, each one a piece of work that ends in a commit. First the pattern: one complete page or
      screen, `npx --no -- lernapps plan add --at pattern "<task>"`. Then the others, one call each:
      `npx --no -- lernapps plan add --at pages "<task>"`. Each task says what it builds and what it shows.
- [x] Draw a sketch of each screen, component or interactive exercise: a static SVG or image, or the steps with what
      learners see after each. Keep the files in `.vibe/sketches/`.
- [x] Show the creator, short: goal, competencies by chapter, the Code tasks, the sketches, and the content method in
      plain words (what learners see and do, what the app cannot do). At most 2 questions.
- [x] **Checkpoint:** confirm the plan and the content method. Stop and wait for an explicit yes. Changes: change
      them, then ask again.
      Creator: Ja, du darfst auch auf Wikipedia oder das klexikon zugreifen

### Content method

<!-- One line each: the patterns and where; the figures and how they are made; the data files; each component, what it
checks and what it cannot; how a later agent adds a chapter. It becomes the content guide in Code. -->
<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->
- Kapitel `ordnung-oder-freiheit` (6 Seiten): `start` (Wiederholung napoleon, ende-des-reiches-1806; Zeitstrahl, Leitfrage), `wiener-kongress` (Karte Stand 1815), `nationalbewegung`, `liberalismus-und-nationalismus`, `restauration`, `hambacher-fest` (Bild/Rede als Quelle, Fahne heute, Urteil, Waage 1).
- Kapitel `revolution-1848` (4 Seiten): `start` (recap was-ist-eine-revolution), `revolution-1848`, `paulskirche` (Karte groß-/kleindeutsch), `scheitern-1848` (Waage 2, Urteil).
- Kapitel `kaiserreich` (5 Seiten): `start` (recap konstitutionelle-monarchie, antworten-auf-die-soziale-frage, sozialismus-und-kommunismus), `reichsgruendung-1871` (Karte, Kaiserproklamation als inszenierte Quelle), `verfassung-des-kaiserreichs` (Schaubild, Vergleich 1791), `obrigkeitsstaat-und-militarismus` (Hauptmann von Köpenick), `bismarcks-sozialpolitik` (Waage 3, Urteil, Gegenwartsbezug).
- Muster: Einstieg mit Frage/Material, Erklärung, Merke, Übung steigend (erkennen, anwenden, begründen); Pflichtübung je Seite aus single-choice, multiple-choice, true-false, ordering (ohne Zahl in Optionen), matching, number.
- Bilder: eigene SVG (Waage, Fahne, Kaiserproklamation als Nachzeichnung) mit Herkunft; beschriftet über `labelled-figure`.
- Komponenten nur zur Anzeige (G-01, G-02, G-03). Kapitel 4 ergänzt ein späterer Agent als Kapitel `gleiche-rechte` in `src/app.yaml`.
- Muster je Kompetenz: Begriffe → Zuordnen/Einfachauswahl mit Fehlvorstellungen; Abläufe → Ordnen ohne Zahlen; Quellen → Kärtchen plus Einordnungsfrage; Urteil → Einfachauswahl mit vier glaubhaften Urteilen. Falsche Antwort: die Rückmeldung nennt die Fehlvorstellung, nie die Lösung.
- Engagement je Seite: Einstieg mit Ziel und kurzer Szene (Paris 1848, Köpenick 1906), dann Erklärung mit Karte, Tabelle oder Bild, dann Übung; Belohnung: Urteil mit der Waage am Kapitelende; Geschichte: die Waage „Einheit – Freiheit“ trägt durch alle drei Kapitel.
- Figuren/Komponenten: Karte zeigt Stände (Bund 1815, Paulskirche groß-/klein, Reich 1871), man schaltet um und liest den Satz darunter; Schaubild zeigt, wer wen ernennt, wählt oder berät, die Sätze darunter tragen die Pfeile; Zeitstrahl zeigt den Kapitelabschnitt. Sie zeigen nur, geübt wird mit Blöcken.
- Wiederholungen statt Nachbau: napoleon, ende-des-reiches-1806, was-ist-eine-revolution, konstitutionelle-monarchie, antworten-auf-die-soziale-frage, sozialismus-und-kommunismus.

## Code

<!--
- Build the app, locally on `work`, on your own. After each task: `plan done`, then one commit with the work and this
  plan. The hooks check each commit; a failing check is fixed from its message, as skill `lernapps-cli` says.
-->

### Tasks

- [x] Load skill `lernapps-cli`. Create the app as its section "Create" says:
      `npx --no -- lernapps create --archetype explainer`.
- [x] Fill the content guide `.agents/skills/app-content/SKILL.md` from "Notes" and "Content method": every heading,
      no "FILL IN" left. Commit it before any content.
- [x] Load skill `lernapps-explainer`.
- [x] Load skill `lernapps-content-questions`. Read whole, with your file tool, each reference that "Read when" of
      skill `lernapps-explainer` names for this app's content.
- [x] Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
- [x] Musterseite: Kapitel 1, Seite Hambacher Fest aus vorbau/src einspielen (Karte, Waage, Quelle, Urteil) und im Build prüfen
<!-- tasks: pattern (1 added): the one page or screen that is the pattern for the others -->
- [x] Load skill `lernapps-learner-check` and do its learner check on the pattern page. Fix what it finds.
- [x] Do the subject check of skill `lernapps-learner-check` on the pattern page. Fix what it finds.
- [x] **Checkpoint:** the pattern page. Show the creator the page and ask whether the others may follow it. Stop
      and wait. A change: change the pattern first.
      Creator: Ja
- [x] Kapitel 1 (Start, Wiener Kongress, Nationalbewegung, Liberalismus und Nationalismus, Restauration) aus vorbau/src einspielen
- [x] Kapitel 2 (Start, Revolution 1848, Paulskirche, Scheitern) einspielen
- [x] Kapitel 3 (Start, Reichsgründung, Verfassung, Obrigkeitsstaat, Sozialpolitik) einspielen
- [x] Zwei Prüfer (Lernende, Fach) und Funde einarbeiten; Vorschau-PR work nach main
<!-- tasks: pages (4 added): the other pages or screens, after the pattern -->
- [x] Update the content guide so that it describes the app as built (`app-content-matches`).
- [x] Run `npx --no -- lernapps check` until it passes.
- [x] Look at every screen and state, at 360 px and on a desktop, as "Look at the app" of skill `lernapps-cli` says.
      Compare each with its sketch.
- [x] Do the whole-app check of skill `lernapps-learner-check`. Fix what it finds; write under "Notes" what.
- [x] Do the subject check of skill `lernapps-learner-check` on all pages. Fix what it finds; write under "Notes" what.

## Commit

<!--
- Put the app on GitHub, publish it with the creator's yes, then list it. A push to `main` publishes.
- Open the pull requests (to `main`, to the catalog) without asking: they publish nothing.
- The creator asked to stop before publishing (a trial): stop here and say so.
-->

### Tasks

- [x] Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [x] Load skill `lernapps-github`. Set up the repository and Pages as it says.
- [ ] Push `work`, open the preview pull request and see its checks to green, as skill `lernapps-github` says.
- [ ] **Checkpoint:** publish. Show what the app does and the preview link from the comment "Vorschau der App". Ask
      whether it may go online. Stop and wait for the yes.
- [ ] Load skill `lernapps-commit`. Publish as skill `lernapps-github` says, and confirm at the address it names that
      the app shows.
- [ ] Load skill `lernapps-listing`. Write the entry under "Entry draft" as it says, with the creator's answer to
      "Finding the app".
- [ ] Fill the retrospective.
- [ ] Commit this plan on `main` and push it: the listing check and the review read it there.
- [ ] **Checkpoint:** list. Open the listing pull request as skill `lernapps-listing` says, without asking first: the
      pull request is the review. See it to "bestanden", then show the creator the pull request and its result.
- [ ] If the plan changed since its last push, commit it on `main` and push again.

### Entry draft

<!-- YAML valid against the entry schema the listing skill names. Only known values, never invented. -->

```yaml
```

## Retrospective

<!-- At the end of Commit, before the listing pull request. Facts, short, no names. Read by review and evals. -->

### Phases reached

<!-- Last phase completed, checkpoints passed. E.g. "commit; confirmed, published". -->

### Creator turns after the plan

<!-- Number of creator messages after the confirmation, topic of each. Target: at most 3. -->

### Where I had to guess

<!-- Each gap in plan, skills, messages or answers, and your choice. "None" if none. -->
