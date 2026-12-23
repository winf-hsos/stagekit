---
name: stagekit
description: Foliensätze als HTML mit stagekit entwerfen und bauen (SVG-Zeichnungen, eingebettete Demonstratoren, Design aus theme.css). Erst Basisinfos erfragen, dann das Deck direkt bauen und als Feedback-Material vorlegen; ein Markdown-Entwurf nur auf ausdrückliche Ansage. Für neue Vorträge, Lehrveranstaltungs-Inputs und Änderungen an bestehenden stagekit-Decks.
---

# stagekit: Foliensätze als HTML entwerfen und bauen

Ein Deck ist eine HTML-Datei mit Notizen und Zeichnungen in einem kleinen Skript; die Designwerte kommen aus der `theme.css`, erzeugt aus der `style.toml` des Projekts. `<stagekit>` steht im Folgenden für den Ordner, in dem das Repository liegt.

| Datei | wann lesen |
|---|---|
| [docs/design-rules.md](docs/design-rules.md) | **vor dem Bau eines Decks ganz:** alle Gestaltungsregeln und was die Werkzeuge davon prüfen |
| [docs/api.md](docs/api.md) | beim Schreiben von HTML und `deck.js`: Gerüst, Layouts, Zeichenfunktionen, Abfragen, Diagramme, Animationen, `style.toml` |
| [docs/deck-strategies.md](docs/deck-strategies.md) | bei einem neuen Satz oder einer neuen Gliederung: Dramaturgie nach Publikumsziel |
| [examples/animations/guide.html](examples/animations/guide.html) | bei einer animierten Zeichnung: Bildfolge und Code nach Lernziel |
| [docs/website.md](docs/website.md) | nur wenn Decks auf eine Website kommen |

## 1. Basisinfos klären

Briefing, vorhandenes Deck und `style.toml` liefern das meiste. Was offen ist und den Satz verändern würde, in **einem** kompakten Dialog fragen. Bei einer Änderung an einzelnen Frames direkt dort einsteigen.

1. **Thema und Publikumsziel:** Was soll das Publikum danach entscheiden, erklären oder tun können? Daraus folgt der Decktyp.
2. **Publikum und Vorwissen.**
3. **Anlass und Dauer,** Faustregel deutlich unter zwei Minuten je Inhaltsfolie. Wird der Satz einmal gehalten oder kehrt er wieder?
4. **Sprache der Folien:** die des Publikums, einmal in der `style.toml` festgelegt (`[stagekit] language`), danach gilt sie für alles auf den Folien, auch für Beispielsätze und Beispieldaten. Skript und Notizen dürfen eine andere Sprache haben.
5. **Eröffnung:** Jeder Satz beginnt mit einem Symbolfoto samt Geschichte; nach dem Motiv fragen, wenn keines genannt ist.
6. **Design:** die `style.toml` des Projekts oder eine eigene? Für Vorträge im Namen der Hochschule `preset = "hsos"`.
7. **Interaktives:** Gibt es Demonstratoren, Live-Daten oder Fragen ans Publikum, die auf eine Folie gehören?

## 2. Direkt bauen

Das gebaute Deck ist die Diskussionsgrundlage; einen Zwischenschritt über Markdown gibt es nicht. Gliederung, Zeichnungen, Bilder, Aufbau und Animationen entscheidet der Agent nach den Regeln selbst. Agenda, Teiltitel und Diagrammtitel dürfen die Lösung einer Lernfrage nicht vorwegnehmen, deshalb die Reihenfolge aus Publikumssicht lesen.

**Nur auf ausdrückliche Ansage** entsteht vorher ein `entwurf.md`, und gebaut wird erst nach Freigabe: Kopf mit Titel und Status, dann `## Teil N: <titel>` und je Folie `### Folie N` mit Folientext in Backticks, Bild oder Zeichnung, **Dazu sagen.** sowie Abfragen und Animationen mit ihren Schritten.

### Anlegen

- **Neuer Satz:** `python <stagekit>/tools/new_deck.py slides/<kurzname> --title "…"` legt HTML, `deck.js`, Theme, `skript.md` und Startskript an, mit der nächsten `style.toml` und der vorhandenen Framework-Kopie. Ein bestehendes Deck direkt bearbeiten.
- **Design geändert?** Nach jeder Änderung an der `style.toml` die `theme.css` neu erzeugen: `python <stagekit>/tools/theme.py style.toml <ordner>/theme.css`.
- **Dateiname:** Die HTML-Datei heißt nach dem Titel, nicht `index.html`, denn das PDF übernimmt den Namen: kleingeschrieben, mit Bindestrichen, nur ASCII, höchstens etwa 50 Zeichen. Bestehende `index.html` bleiben, bis sie jemand bewusst umbenennt; dann Einbettungen, Sync-Skripte und Links mitziehen.
- **Titelfolie:** Modul oder Anlass und vortragende Person. Ein Datum steht nur auf einem Satz, der genau einmal gehalten wird.
- **Gerüst:** `slide title` und `slide agenda` bleiben leer und füllen sich aus den Attributen am `div.deck`; je Teil eine Folie `slide part` mit `data-part`.

### Folien

- **Inhaltsfolie:** `<h2>` als kleine Überschrift, `.content` mit `.header`, `.statement`, `.lines`, `.code`, `.sidenote` oder `.remark`, dazu `.footnote` und `<aside class="notes">`. Vor eigenem CSS in `docs/api.md` nach einem fertigen Layout sehen.
- **Aufbau in Schritten:** `data-step="n"`. Ändert ein Schritt Inhalte, behalten die Container ihre Größe (feste Höhe, oben ausgerichtet, gleich lange Texte), sonst springt die Folie. Jeder Schritt ist ein Frame mit eigener Nummer; auch `skript.md` zählt Frames.
- **Zeichnungen:** SVG aus `draw.js` in `<div class="figure" id="…" data-alt="…">`, geschrieben von `deck.js`; je Schritt neu über `data-on-show` und `data-on-step`. Diagramme mit `d.chart()`, Abläufe mit `anim.js`.
- **Beschreibungen:** Jede Zeichnung (`data-alt`), jedes Bild (`alt`) und jeder iframe (`title`) sagt in einem Satz, was zu sehen ist.
- **Skript:** `skript.md` entsteht parallel als eigenständig lesbarer Text in Folienreihenfolge. Jede inhaltliche Änderung am Deck zieht sie im selben Arbeitsgang nach.

### Bilder

- **Erzeugt, nicht gesucht, und großzügig:** Für Eröffnung, Themenwechsel, Schluss und jede Szene, die eine Aussage trägt, `python <stagekit>/tools/image.py "<beschreibung>" img/<name>.png --size 3840x2160`.
- **Auftrag ausformulieren:** Motiv, Blickwinkel, Licht, Stimmung und bei Folienfotos der schwarze Hintergrund. Freigestellte Objekte mit `--transparent`.
- **Als JPEG laden** (Qualität 92, `subsampling=0`), damit das PDF klein bleibt; das PNG liegt als Original in `img/original/`. Freigestelltes bleibt PNG.
- **Fußnote** `image: ai-generated (<modell>)` mit der Kennung, die das Werkzeug ausgibt; ältere Folien behalten das Modell, das ihr Bild wirklich erzeugt hat.
- **Fehlt `OPENAI_API_KEY`,** den Nutzer fragen. Keine Schlüsseldatei anlegen, kein Platzhalterbild und die Fotofolie nicht stillschweigend weglassen.

## 3. Prüfen

1. **Exportieren:** `python <stagekit>/tools/export.py <deck>.html` schreibt PDF, Einzelbilder und Kontaktbogen und prüft Schritte, Schriftgrößen und Überläufe. Steht `WARNUNG` in der Ausgabe oder bleibt eine Prüfung ohne Ergebnis (`could not check`, `unchecked` größer null), ist der Export nicht fertig; ein Deck mit einer springenden Folie auch nicht.
2. **Ansehen:** jede Folie und jeden Schritt in voller Größe, jede Animation einmal im Browser. Bei eingebetteten Seiten ins PDF sehen; bleibt der Rahmen leer, `--pdf-raster` nehmen.
3. **Publikumsprobe:** `python <stagekit>/tools/review.py <deck>.html --audience "<wer zuhört>" --minutes <dauer>` schreibt nach `review/`. Die Warnungen beheben oder begründen, `story.md` als Geschichte lesen: Wo sie stockt, fehlt eine Folie oder eine ist doppelt.
4. **Fremde Augen:** Das Probepublikum darf nicht der Agent sein, der gebaut hat. Ein Hilfsagent bekommt nur `audience.md` und `sheet.png`; ohne Hilfsagenten fragt `--ask` ein Modell über die OpenAI-API (gesendet werden Folientext, Notizen und Kontaktbogen). Geht beides nicht, liest der Agent `audience.md` selbst und sagt beim Vorlegen, dass die Probe schwächer ist. Befunde einarbeiten, die übrigen mit Foliennummer nennen.

Für kleine Änderungen genügt `export.py <deck>.html --frames 12`; das rendert die ganze Folie zu Frame 12 mit allen Schritten, `--frames 12-15` genau diesen Bereich, und prüft nur auf Überlauf. Ändern sich Aufbau oder Schrift, kommt ein Lauf mit `--steps --fonts` dazu. Bei Änderungen am Theme oder an gemeinsamem Layout und zur Übergabe den ganzen Satz exportieren.

## 4. Vorlegen und überarbeiten

- **Vorlegen:** Pfade zu Deck, PDF und Kontaktbogen, eine kurze Übersicht der Teile mit ihren Frames und die Stellen, an denen eine Annahme steckt (Beispiel, Zahl, Motiv).
- **Rückmeldungen** nennen meist einen Frame. Den Inhalt im Deck suchen, HTML, Zeichnung und Skript anpassen und mit `--frames` prüfen.
- **Die HTML-Datei ist die Quelle.** Änderungen laufen direkt dort und in `deck.js`, nie über einen Neubau.

## Framework-Kopie und Start

- **Die Kopie im Projekt erneuert nur `python <stagekit>/tools/sync.py <projektordner>`**, das auch die Cache-Kennung in den Decks setzt; `--check` meldet nur. `export.py` sagt, wenn eine Kopie abweicht. Was ein Deck nach einer neuen Fassung tun muss, steht im `CHANGELOG.md`.
- **`deck.js`** mit `?v=<datum>` einbinden und die Zahl bei jeder Änderung hochzählen, sonst zeigt der Browser die alte Fassung.
- **Startskript:** `python <stagekit>/tools/start_script.py <ordner>/<deck>.html` erzeugt `start-presentation.cmd`, das einen lokalen Server startet und das Deck öffnet; Abfragen und Demonstratoren brauchen diese echte Adresse. Nach Umbenennen oder Verschieben neu erzeugen.
- **Beim Bauen:** `python -m http.server <port> --bind 127.0.0.1` in dem Ordner, der Deck und Framework enthält; `?slide=N` öffnet einen Frame.

## Änderungen an stagekit selbst

Ein eigener Agent pflegt stagekit (Sitzung `stagekit`, Ordner `02 - Lehrinhalte\stagekit` im Hochschulordner). **Alle anderen ändern nichts im Repository und committen nicht.** Wünsche und Fehler gehen in die eigene `STATUS.md` unter „Für die zentrale Stelle relevant“ oder als Frage an die Sitzung `stagekit`; Aufträge erteilt nur die zentrale Stelle. Bis dahin hilft sich ein Deck mit einer eigenen Regel im Deck, nie in seiner Kopie des Frameworks, denn die überschreibt `sync.py`.

Für den Pfleger gilt:

- **Jede Änderung** an Framework, Werkzeugen, Vorlage, dieser Datei oder `docs/` bekommt im selben Commit einen Eintrag unter „Unveröffentlicht“ im `CHANGELOG.md`: was sich geändert hat und was bestehende Decks tun müssen. Reine Tippfehler brauchen keinen.
- **Regeln stehen an genau einer Stelle.** Eine neue Gestaltungsregel kommt nach `docs/design-rules.md`, in ein bis zwei Sätzen; Anlass und Datum stehen im `CHANGELOG.md`. Was sich messen lässt, prüft `review.py` oder `export.py`.
- **Vor jedem Commit `python tools/selftest.py`.** Soll sich das Aussehen ändern, die gemeldeten Frames ansehen und mit `--update` im selben Commit übernehmen.
- **Rückwärtskompatibel bleiben.** Was bestehende Decks verändert, braucht Nicolas' Wort und eine neue Hauptversion.
- **Releases** macht `python tools/release.py patch|minor|major`; gepusht wird nur auf Nicolas' ausdrückliches Wort (`git push origin main vX.Y.Z`). `python tools/copies.py <ordner> …` zeigt, welche Projekte welche Fassung haben.
- Code, Kommentare, Commits, README und `CONTRIBUTING.md` sind englisch; diese Datei, `docs/` und `CHANGELOG.md` bleiben deutsch.
