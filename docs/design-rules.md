# Gestaltungsregeln

**Vor dem Bau eines Decks ganz lesen.** Hier steht jede Regel mit ihrem Grenzwert
und, wo er beim Entscheiden hilft, mit ihrem Grund. Markup und Aufrufe stehen in
`docs/api.md`. Die lange Fassung mit Entstehungsdaten und Anlässen liegt in
[v0.21.0](https://github.com/winf-hsos/stagekit/blob/v0.21.0/docs/design-rules.md)
und wird nicht fortgeschrieben.

## Was die Werkzeuge prüfen

Diese Punkte muss niemand von Hand nachzählen, die Meldungen müssen aber gelesen
und behoben oder begründet werden.

- **`export.py`:** Schriftgrößen außerhalb der vier erlaubten, HTML-Elemente, die zwischen Aufbauschritten springen, Text über dem Folienrand und Text, den `d.box()` selbst setzt, über dessen Kante.
- **`review.py`:** zu viel Text, fehlende Notizen, Stakkato, Zeitbezüge, Adressen ohne Link, Kursives, R-Code, der nach `|>` weitergeht, Punchline ohne `has-punch`, Hex-Farben, Fotos als PNG, Bilder und Zeichnungen ohne Beschreibung, Zahl oder Zitat ohne Quelle, `compare` ohne Beschriftung, zu lange Antworten einer Abfrage, zu volle Checklisten, Zeitleisten, Zitate, Bilderreihen und `clippings`, Gegensätze in einer Liste, unbekannte Symbole, denselben Kernsatz oder dasselbe Layout mehrmals, viele neue Begriffe auf einmal und eine Sprechzeit, die nicht zur Dauer passt.

**Die Prüfungen haben blinde Flecken:** Text in `d.verdict()` und frei gesetzte `d.label` werden nicht gegen ihren Kasten gemessen, Bewegungen innerhalb einer Zeichnung und Schriftgrößen, die erst ein späterer Schritt zeichnet, nicht gemeldet; Wortmenge und Layoutfolge gelten nicht für Zeichnungen. Stakkato erkennt `review.py` nur an sehr kurzen Sätzen und nicht in den Notizen, Zeitbezüge nur an gängigen Wendungen und nie im `skript.md`.

Was dort nicht steht, sieht nur, wer hinschaut: **Jede Folie und jeden Aufbauschritt einzeln in voller Größe ansehen, bevor das Deck gemeldet wird**, denn abgeschnittene Beschriftungen, zu tief sitzender Text und Kollisionen fallen im Kontaktbogen nicht auf.

## Sprache und Text

- **Eine Aussage je Folie, wenig Text.** Die Aussage steckt im Bild, der Rest in den Notizen.
- **Keine Stakkato-Sätze** in Punchlines, Merksätzen, Titeln und Notizen: nicht „a chatbot talks. an agent acts.“, sondern ein verbundener Satz wie „a chatbot only answers, while an agent acts on its own until the goal is reached.“ Ein kurzer Satz nach einem längeren ist in Ordnung, eine Kette davon nicht. Listen in Schritten sind kein Stakkato, solange jede Zeile ein eigener Punkt ist.
- **Keine Zeitbezüge in Lehrdecks:** kein „next week“, „this semester“, „last time“, kein Datum und kein Verweis auf vorige oder folgende Sitzungen, weder auf Folien noch in Notizen und Skript. Ein Deck soll an jeder Stelle jedes Plans laufen.
- **Kleinschreibung** gilt für englische Folien (`--lowercase`); deutsche Folien behalten ihre Großbuchstaben (`language = "de"` in der `style.toml`). Code, Eigennamen und Abkürzungen bleiben groß: `class="keep-case"`, in Zeichnungen `keepCase: true`.
- Kein Kursiv, keine Effekte auf Text, keine Übergänge zwischen Folien außer Magic Move.
- **Kein einzelnes Wort in der letzten Zeile.** In HTML verbindet stagekit die letzten zwei Wörter selbst; in Zeichnungen setzt der Agent die Zeilen entsprechend.
- **Adressen sind Links:** sichtbar die kurze Form ohne `https://`, dahinter die volle Adresse. Das gilt auch für Quellen in Fußnoten.
- **Punchline** nur, wo ein Satz den Kern der Folie trägt: `<div class="punch">` am unteren Rand, die Folie dazu mit `has-punch`. Nie eine gelbe Zeile frei in eine Zeichnung setzen.
- **Tasten** stehen als Kappen, `<kbd>ctrl</kbd>` im Text und `d.keys` in Zeichnungen, benannt wie auf der Tastatur und klein geschrieben. Mac-Tasten stehen in der Erklärung, nicht als zweite Reihe Kappen.

## Farbe und Schrift

- **Vier Schriftgrößen:** 20, 32, 48 und 80 px (`--tiny`, `--small`, `--normal`, `--large`, in Zeichnungen `size: 20 | 32 | 48 | 80`). Passt etwas nicht, ändert sich das Layout, nie die Größe. Einzige Ausnahme ist die Anzeigegröße für die Zahl in `number` und das Anführungszeichen in `quote`.
- **Dieselbe Textsorte hat im ganzen Deck dieselbe Größe:** Achsen-, Ein- und Ausgabelabels, Bildunterschriften und Erklärzeilen in 32 und die Erklärzeilen in Grau, Werte und Bits in 48 oder 32, nichts davon größer als der Fließtext.
- **Farbe ist Bedeutung** und kommt nur aus dem Theme. Blau verweist und zeigt das Neue im Code, Gelb heißt 1 oder „aktuell“, Grün ist richtig oder Ergebnis, Rot ist Fehler oder sparsamer Hingucker. Eine zweite Betonung nimmt Grün.
- **Zeigt eine Zeichnung echte Farben**, etwa rotes Licht, tragen Beschriftungen und Zeiger dort Weiß und das Urteil steht in der Punchline, sonst konkurrieren zwei Lesarten. Eine Ausnahme braucht einen Kommentar neben der Zeichenfunktion.
- **Codeschrift für alles, was der Rechner liest:** Bits, Adressen, Bezeichner, Formeln. Bitfolgen in Vierergruppen; was untereinander steht, wird Stelle für Stelle ausgerichtet, Gleichheitszeichen fest, Dezimalzahlen rechtsbündig.
- **Formeln werden gesetzt, nicht getippt:** `d.formula` mit `_` und `^`. Brüche, Summen und Wurzeln gehören auf die Konzeptseite, nicht auf eine Folie.

## Layout

- **Erst das vorhandene Layout, dann eigenes CSS.** Für Foto neben Text, Bilderreihen, wechselnde Bildzeilen, Begriffe mit Erklärung, Blöcke nebeneinander und Tabellen gibt es `photo-side`, `pictures`, `captions`, `terms`, `side-by-side` und `rows` (`docs/api.md`, „Bilder, Begriffe und Tabellen“). Fehlt eine Form in mehreren Decks, geht das als Wunsch an den Pfleger von stagekit.
- **Nichts läuft über seinen Platz, und das wird vor dem Bau gerechnet:** Textbreite ist Zeichen × Größe × 0,6.
  - Kasten in einer Zeichnung: längste Zeile plus 20 Einheiten Rand je Seite, die Rechnung als Kommentar daneben. Passt es nicht, wird der Kasten breiter oder der Text kürzer.
  - `verdict`-Kasten mit zwei Zeilen: mindestens 164 hoch bei `size: 32`, mit `inset: 36`.
  - Abfrage: Antworten bis rund 26 Zeichen, die Frage höchstens zwei Zeilen.
  - Spalten: längste Zeile gegen die Spaltenbreite rechnen; der Folieninhalt ist 1680 breit, abzüglich der Lücken. Eine Spalte nur für ein Logo bekommt eine feste schmale Breite.
- **`.content` deckt die ganze Folie ab** und zentriert senkrecht. Ein hoher Block bekommt `style="top: 150px"`, damit er unter der Überschrift bleibt.
- **Großzügige Abstände:** 40 bis 60 px zwischen Zeilen und Spalten, mindestens 100 px zwischen Beschriftung und Wert.
- **Textblöcke ohne Rahmen nebeneinander** sind so breit wie ihr Text und verteilen sich über die ganze Breite, der erste am linken, der letzte am rechten Rand (`side-by-side spread`). Was zusammengehört, etwa Code und Ergebnis, bleibt mit festem Abstand beieinander (`side-by-side`). Karten mit Rahmen und Listen mit Trennlinie bleiben gleich breit.
- **Gleicher Inhalt, gleiche Stelle:** Steht dieselbe Tabelle oder Zeichnung auf zwei Folien hintereinander, steht sie pixelgleich.
- **Tabellen** nehmen `.tt` für Bits, Codes und Zahlen, `.rows` für Wörter und `table.sum` für schriftliche Addition, ohne eigene Rahmen.
- **Demonstratoren** laden mit `?embed=1` und ihren Startparametern in der Adresse, in `.embed.z125` oder `.z150`; auf der Folie steht sonst nur die Überschrift `try it: …`. Nach dem Export ins PDF sehen; bleibt der Rahmen leer, hilft `--pdf-raster`.

## Code

- **Code auf Folien läuft kopiert sofort:** vollständige Zeilen, echte Einrückung, keine Auslassungen. Den Kopierknopf setzt stagekit; rechts vom Block bleiben dafür rund 80 px frei.
- **R:** nach jeder Pipe `|>` und jedem `+` in `ggplot()` eine neue Zeile, zwei Leerzeichen eingerückt. Wird der Block zu lang, auf zwei Folien teilen oder in `small` setzen.
- **Hervorgehoben wird, was die Folie einführt:** ein bis drei Stellen in Blau mit `<span class="hl">`.
- **Syntaxfarben** mit `data-language="python"` oder `"r"`. Der Sprachname bleibt sichtbar, wo die Sprache wechselt; ist sie klar, kommt `data-hide-language` dazu.
- **Abbildungen aus Code** tragen ihren Code unsichtbar als `<div class="code figcode">`, und zwar so, wie das Publikum ihn schreiben würde, ohne Folien-Design; das Skript, das die Abbildung zeichnet, benutzt denselben Code plus Design. Sichtbar steht der Code nur auf der Folie, die ihn einführt.

## Zeichnungen

- **So groß wie die Fläche erlaubt**, nur über die viewBox skaliert. Linien und Rahmen in `--white` oder `--gray-light`, Inaktives in `--gray-dark`.
- **Verbinder liegen hinter den Kästen** und enden an deren Kante: erst Linien, dann Kästen, dann Beschriftungen (`d.layers`). Pfeile in einen Kasten liegen auf dessen Mittelachse.
- **Leitungen** nur waagerecht und senkrecht, Eingaben als `d.toggle`, Ausgaben als `d.lamp`, Strom in Gelb.
- **Vom Rand der viewBox** jeden Strich um mindestens seine halbe Breite einrücken, sonst wird er halb abgeschnitten.
- **Beschriftungen sitzen mittig zu ihrem Gegenstand** (`centerY`), nie auf einer selbst gerechneten Grundlinie. Eingabelabels stehen rechtsbündig vor dem Pfeil, Ausgabelabels linksbündig dahinter. Andere Abweichungen nur mit Grund, etwa eine gemeinsame Kante oder eine drohende Kollision.
- **Mehrere Zeilen im Kasten stehen linksbündig**, der Block als Ganzes mittig; zentriert wird nur eine einzelne Zeile. `d.box` und `d.verdict` zentrieren jede Zeile, deshalb den Kasten leer zeichnen und die Zeilen mit `d.label` an die linke Kante `x + (breite - zeichen_der_längsten * size * 0.6) / 2` setzen. Oben und unten bleibt derselbe Abstand, gemessen an der sichtbaren Textkante, und unter der letzten Zeile mindestens eine halbe Zeilenhöhe. Passt es nicht, wächst der Kasten.
- **Fertige Elemente statt Handarbeit:** `d.ipo` für Eingabe, Verarbeitung, Ausgabe; `d.highlight` für eine markierte Textstelle (ein Kasten über die ganze Stelle, die Zeichen darin selbst in dieselbe Farbe setzen); `d.closeup` für ein Detail in Foto oder Screenshot; `d.anchor` und `d.connect` für Verbinder zwischen Knoten; `d.chart` für Diagramme.
- **Bewertungen mit `d.verdict`:** grüner Rahmen mit Haken, roter mit Kreuz, gelber mit Warndreieck (`"caution"`) für Plausibles, das noch niemand geprüft hat. Unbewertete Nachbarn bekommen `verdict(…, null)`, damit ihr Text auf gleicher Höhe sitzt.

## Bilder und Symbole

- **Eröffnung und Schluss** als Symbolfoto rechts mit Frage oder Satz links, Fußnote `image: ai-generated (<modell>)`. Text links neben einem Foto im Format 16:9 braucht `photo-side`, denn in voller Höhe ist das Foto so breit wie die Folie und liegt unter dem Text. Dort bleiben rund 550 px, also etwa 20 Zeichen je Zeile und ein bis zwei Sätze; ein schmaleres Foto lässt mehr Platz.
- **Jedes Bild hat eine Beschreibung:** `data-alt` an der `.figure`, `alt` am Bild, `title` am iframe. Sie sagt in einem Satz, was zu sehen ist und worauf es ankommt, in der Sprache der Folien, ohne „Bild von“. Reine Zierde bekommt ein leeres `alt=""` oder `data-alt=""`.
- **Bootstrap Icons** (`tools/icon.py`) begleiten eine Aussage, höchstens eines je Folie, grau (`--gray`; das Werkzeug gibt ohne Angabe Blau aus) oder in der Bedeutungsfarbe ihres Gegenstands, neben einer Überschrift in deren Größe und Farbe, nie als Aufzählungszeichen oder Schmuck. Der mitgelieferte Lizenzkommentar bleibt stehen.

## Aufbau, Animation, Magic Move

- **Animiert wird, was in der Sache ein Ablauf in der Zeit ist:** etwas bewegt sich oder fließt, ein Verfahren arbeitet Schritt für Schritt, ein Zustand geht in einen anderen über, ein Blick geht vom Ganzen ins Detail. Der Agent entscheidet das selbst und lässt es im Zweifel; für Text und Listen genügt `data-step`.
- **Jeder Zwischenstand ist als Standbild verständlich**, denn er ist eine Seite im PDF.
- **Ein Abschnitt** dauert höchstens rund drei Sekunden und bewegt einen Gegenstand. Längere Abläufe werden geteilt.
- **Betriebsart:** schrittweise, wenn jeder Abschnitt einen Satz braucht; `hold()`, wenn der Ablauf zum Erklären anhalten soll; `auto: true`, wenn die Folge als Ganzes wirkt. `autostart` nur auf Nicolas' Wunsch.
- **Rückwärts (`back: "play"`)** nur, was umkehrbar ist, etwa Kamerafahrt, Ein- und Ausblenden, Umfärben; nie eine Anfrage, ein Signal oder ein Sortieren.
- **Farben behalten ihre Bedeutung:** Gelb ist aktiv, Grün Ergebnis, Rot Fehler.
- **Kamerafahrten** behalten das Seitenverhältnis der viewBox. Steht Text im Bild, zoomen sie um 1,5 oder 2,5, damit die Schriftgrößen auf erlaubten Stufen landen.
- **Text auf Fotos** braucht ruhigen Grund: außerhalb des gezeigten Gegenstands abdunkeln, Deckkraft rund 0,7.
- **Was sich bewegt**, heißt `d.g("name", …)` und steht schon vor dem Start am Anfang seines Wegs, sonst springt es. Der Weg ist die Verbindung aus `d.connect`, deren Enden der Player selbst einrückt, oder eine unsichtbare Linie, die an beiden Seiten vor den Kästen endet.
- **Bewegung im Leerlauf (`idle`)** nur, wo in der Sache etwas weiterläuft: `"flow"` für Fließendes, `"blink"` für Takt, `"pulse"` für den Gegenstand, mit dem es weitergeht. Höchstens eine je Zeichnung, nie auf Text, beendet mit `still(…)`.
- **Magic Move (`data-morph`)** verbindet zwei Folien, wenn derselbe Gegenstand auf beiden vorkommt und die Beziehung zur Aussage gehört: Überblick und Detail, Kasten wird Überschrift, dieselben Elemente neu geordnet. Wenige Elemente je Wechsel, sprechende und je Folienpaar eindeutige Kennungen, bei gleichem Thema dieselbe Überschrift, nicht bei jedem Folienwechsel.
- **Nach dem Bau ansehen:** die Animation im Browser mit ←, → und R, einen Abschnitt mit `export.py --motion N`, einen Magic Move mit `?slide=N&morph-t=0.5` und `&morph-back`. Auf kreuzende Beschriftungen, doppelten Text und verdeckte Ziele achten.

## Signature-Layouts

Sie setzen Akzente an den Stellen, die man sich merken soll. Der Agent setzt sie ein, wo die Folie genau diese Form hat, sparsam und nie zweimal dasselbe hintereinander.

| Layout | wann | Grenzen |
|---|---|---|
| `number` | eine Zahl trägt die Aussage | ein erklärender Satz, Quelle Pflicht; Jahreszahl oder Code mit `data-count="off"` |
| `quote` | jemand anderes hat den Gedanken besser gesagt | bis 25 Wörter, wörtlich und belegt, Person und Jahr; nie ein erzeugtes Porträt einer echten Person |
| `fullbleed` | ein Bild wirkt für sich: Eröffnung, Themenwechsel, Schluss | das Wichtige liegt in der oberen Bildhälfte, unten liegt das dunkle Band |
| `timeline` | eine Entwicklung in der Zeit ist die Aussage | bis sieben Ereignisse, je eines pro Schritt; ab fünf nur kurze Zusatzzeilen |
| `compare` | der Unterschied zweier Fassungen derselben Ansicht | gleicher Ausschnitt, gleiche Größe, beide Seiten beschriftet; `data-stops` führt zur Seite mit der Aussage, `data-sweep` nur bei sofort sichtbarem Unterschied |
| `checklist` | Punkte werden geprüft oder haben eine Art (`data-mark`) | bis acht kurze Zeilen; gleiche Art, gleiches Symbol; Gegensätze in zwei Listen nebeneinander; Offenes bleibt sichtbar offen |
| `trace` | ein Programmschritt hat eine sichtbare Wirkung | Code ohne Zeilennummern, daneben die Wirkung am Gegenstand |
| `readings` | derselbe Wert bedeutet je nach Vereinbarung anderes | zwei oder drei beschriftete Lesarten, der Ausgangswert bleibt stehen |
| `clippings` | der genaue Wortlaut oder das Original zählt als Beleg | ein bis zwei Spalten mit je bis zu drei Ausschnitten, der erste trägt die Aussage; Rand um Schrift lassen, Quelle und Beschreibung Pflicht |

## Diagramme

- **`d.chart()` statt Handzeichnung.** Bilder aus R bleiben richtig, wo das Diagramm selbst Lerngegenstand ist oder eine echte Analyse zeigt.
- **Eine Aussage je Diagramm**, auf die zwei bis vier Schritte hinführen: Achse und Balken, Hervorhebung mit Anmerkung, dann Vergleich oder Ausschnitt.
- **Eine Farbe für die Aussage, der Rest grau.** Mehr als drei Reihen gehören in zwei Diagramme.
- **Säulen** für Zeitverläufe und wenige Kategorien, **`hbar`** für lange Beschriftungen und Rangfolgen, **`likert`** für Bewertungsskalen, weil erst die Verteilung zeigt, ob ein Urteil geteilt oder einhellig ist. Mit `sort` ordnen, wenn die Umordnung etwas zeigt.
- **Ein Ausschnitt wird gesagt:** Beginnt die Achse nicht bei null, steht das in der Notiz, und die Folie davor zeigt den vollen Maßstab.
- **Quelle in die Fußnote;** erfundene Daten nennt die Notiz als erfunden. Nach dem Bau einen Übergang mit `--motion N` ansehen.

## Live-Abfragen

- **Wozu:** Vorwissen, Selbsteinschätzung und Haltungen vorab erfragen, auf die der Vortrag später Bezug nimmt, und kurze Wiederholungen. Immer anonym, nie zur Bewertung, nur Einfachauswahl.
- **Kennungen** (`data-poll`) sind je Deck eindeutig und sprechend (`byte-values`, nicht `q3`) und ändern sich nicht mehr, sobald die Frage gelaufen ist, sonst zerfallen die gespeicherten Ergebnisse.
- **Der Server** steht als `data-live-url` im Deck, nie in stagekit; der Admin-Schlüssel wird mit der Taste L im Browser hinterlegt, nie in einer Datei oder im Chat. Bedienung und Schnittstelle: `docs/api.md`.
