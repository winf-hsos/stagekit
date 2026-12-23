# API und Vorlagen

Nachschlagedatei zum Skill `stagekit` (`SKILL.md`): das Gerüst eines Decks, die
Zeichenfunktionen aus `draw.js`, Live-Abfragen, Animationen (`anim.js`) und
die Vorlage der `style.toml`. Beim Schreiben von HTML und `deck.js` daneben offen halten.

## API-Spickzettel

```html
<div class="deck" data-title="…" data-subtitle="…" data-parts='["a","b"]' data-part-colors='{"a":"#009ee3"}'>
  <section class="slide title"></section>
  <section class="slide agenda"></section>  <!-- ein Klick auf einen Punkt springt zu seinem Teil -->
  <section class="slide part" data-part="a" data-subtitle="optionale graue Zeile"></section>
  <section class="slide">
    <h2>heading</h2>
    <div class="content">
      <div class="header">header</div>
      <div class="statement">statement</div>
      <div class="lines mono"><div>line one</div><div data-step="1">line two, on step 1</div></div>
      <div class="sidenote">sidenote</div><div class="remark">remark</div>
    </div>
    <div class="footnote">footnote</div>
    <aside class="notes">notes</aside>
  </section>
  <section class="slide"><h2>drawing</h2><div class="figure" id="f1" data-alt="what the drawing shows"></div></section>
  <section class="slide"><h2>demo</h2><div class="embed"><iframe src="…" title="what the demo does"></iframe></div></section>
  <section class="slide"><img class="photo" src="img/x.jpg" alt="what the photo shows"><div class="photo-text">question?</div><div class="footnote">image: ai-generated (gpt-image-2.5-flare)</div></section>
</div>
<!-- Reihenfolge ist Pflicht: deck.js VOR stagekit.js. stagekit ruft beim ersten
     Anzeigen die data-on-show-Funktionen auf; stehen sie danach, fehlen sie noch.
     Sichtbar wird das erst im Export, wo jeder Frame frisch mit ?slide=N laedt. -->
<!-- Tab-Icon: stagekit setzt eine Folie in Hochschulblau; ein eigenes
     <link rel="icon" href="…"> im <head> bleibt stehen. -->
<script src="…/stagekit/draw.js"></script>
<script src="deck.js"></script>
<script src="…/stagekit/stagekit.js"></script>
```

```js
const d = window.draw;                       // Farben kommen aus dem Theme
d.svg(w, h, ...parts)                        // Rahmen (viewBox)
d.box(x, y, w, h, text, {border, fill, color, size, mono, dashed, rx})
d.verdict(x, y, w, h, text, ok, opts)   // grüner Rahmen mit Haken (true), roter mit Kreuz (false), gelber mit Warndreieck ("caution"), ohne Zeichen (null)
d.mark(cx, cy, ok, {size})             // nur das Zeichen, überall gleich groß
d.keys(x, cy, ["ctrl", "c"], {color})  // Tastenkappen mit "+" dazwischen, 56 hoch, x linke Kante, cy Mitte; d.keys.width(names) = Gesamtbreite
d.icon(x, y, size, paths, {color})     // Bootstrap-Icons-Symbol; paths aus `tools/icon.py <name> --js`, Standardfarbe Grau
d.highlight(x, w, centerY, size, {color, opacity, pad, rx})  // Kasten über eine ganze Textstelle, Höhe aus der Schriftgröße
d.ipo(y, input, processing, output, {level, active, monoBox})  // IPO-Zeile mit fester Geometrie: Eingabe, Kasten, Ausgabe
d.color("families-transfer")           // benannte Zusatzfarbe aus [colors.<tabelle>] der style.toml
d.formula(x, y, "H = log_2(N)", {size, color, anchor, centerY})  // _ tief, ^ hoch, {} gruppiert
d.label(x, y, text, {size, color, anchor, mono, lineHeight, centerY})  // "\n" bricht um; centerY: mittig zu dieser Hoehe
d.line(x1, y1, x2, y2, {color, width, dashed});  d.arrow(x1, y1, x2, y2, {color, width})
d.wire([[x,y],…], on);  d.dot(x, y, on);  d.gate("and|or|xor|not|nand|nor", x, y, on)
d.lamp(x, y, on, caption, {size});  d.toggle(x, y, on, label, {size})   // vergrößert gezeichnet (scale(2)) mit {size: 16}, damit 32 herauskommt
d.truthTable(["a","b"], ["out"], [{in:[0,0], out:[0]}, …], nowIndex)   // HTML-Tabelle
```

**Verbinder zwischen Kanten.** Knoten als Rechtecke mit `{ x, y, width, height }` in derselben Zeichenfläche beschreiben. `d.anchor(rechteck, "left" | "right" | "top" | "bottom")` liefert die Kantenmitte. Die einander zugewandten Kanten mit `d.connect(von, bis, { color, width, dashed })` verbinden. Die Strecke bleibt hinter den Knoten. Für die Bewegung dieselbe Linie benennen und mit `along` abfahren. An jedem Ende berücksichtigt der Player die halbe Breite oder Höhe des bewegten Objekts, auch beim Rückweg. Zwischen die beiden Kanten muss das Objekt passen. Die Rechtecke, die Linie und die bewegte Gruppe verwenden dieselben untransformierten Zeichenkoordinaten.

```js
const link = d.connect(d.anchor(router, "right"), d.anchor(server, "left"));
// In d.svg(...) vor den beiden Knoten zeichnen.
const connection = d.g("link", link);
// Sobald die Zeichnung im DOM steht:
a.step(a.along("request", "link"));
a.step(a.along("reply", "link", { reverse: true }));
```

**Beschriftete Nahansicht.** `d.closeup(breite, höhe, zielrechteck, beschriftung, { zoom: 2.5 })` liefert `view` für die Kamera sowie die SVG-Teile `shade`, `outline` und `caption`. Das Zielrechteck liegt in Koordinaten der Zeichnung nach Platzierung des Fotos. Die Kamera bleibt innerhalb der Zeichenfläche. Die Beschriftung sitzt neben, über oder unter dem Ziel auf eigenem Grund. Bei wenig Platz wählt der Helfer die nächstkleinere Zoomstufe (2,5 → 1,5 → 1). Ein langer Text kann mit `\n` umbrochen werden. Die [Platinen-Demo](../examples/animations/deck.js) zeigt das vollständige Einblenden.

Hooks: `data-on-show="fn"` und `data-on-step="fn"` auf einer Folie rufen `window.fn(slide, step)`.

**Magic Move zwischen Folien** (wann: `docs/design-rules.md`, „Aufbau, Animation, Magic Move“). Tragen zwei benachbarte Folien je ein Element mit derselben Kennung `data-morph="…"`, gleitet es bei → und ← von seinem Platz, seiner Größe und seinen Farben auf der alten Folie zu denen auf der neuen. Der Rest der alten Folie blendet aus, der Rest der neuen kurz danach ein; eine Überschrift, die auf beiden Folien gleich lautet, bleibt stehen. Das funktioniert mit HTML-Elementen und mit Gruppen in Zeichnungen (`<g data-morph="…">`), auch gemischt: Aus einem Kasten im Überblick wird die Aussage der nächsten Folie. Ein Sprung, ein frischer Aufruf, der Export und das PDF zeigen jede Folie, wie sie ist. `?morph=0` und die Systemeinstellung „Bewegung reduzieren“ schalten es ab. Beispiel: Teil „between slides“ im [Demo-Deck](../examples/animations/animations.html).

```html
<section class="slide"><h2>the parts of a computer</h2><div class="figure" id="fig-parts"></div></section>
<section class="slide"><h2>the parts of a computer</h2>
  <div class="content"><div class="statement" data-morph="cpu">the processor</div>…</div></section>
```

```js
const morphGroup = (key, ...parts) => `<g data-morph="${key}">${parts.join("")}</g>`;
el("fig-parts").innerHTML = d.svg(1680, 600, …, morphGroup("cpu", d.box(660, 120, 360, 140, "processor")), …);
```

Rahmen und Text reisen getrennt: Der Text gleitet von der Mitte des alten zur Mitte des neuen Textes und wächst oder schrumpft dabei. Ein Rahmen, den nur eine Seite hat, blendet aus oder ein. Ändert sich der Wortlaut, geht der alte Text, bevor der neue kommt. Gruppen in zwei Zeichnungen, die in einer Reihe die Plätze tauschen, weichen aus: Was nach rechts wandert, läuft oben herum, was nach links wandert, unten herum. Zum Prüfen zeigt `?slide=N&morph-t=0.4` den Übergang auf Frame N bei 40 % angehalten, mit `&morph-back` den Rückweg von der folgenden Folie. Grenze: Gruppen zwischen zwei Zeichnungen ändern nur Lage und Größe, ihre Farben nicht.

**Beschreibung für Screenreader.** Jede Zeichnung bekommt an ihrer `.figure` ein `data-alt` mit einem Satz, der sagt, was zu sehen ist: `<div class="figure" id="f1" data-alt="Three bits enter a parity box, which gives the bit 0."></div>`. Bei einem Aufbau in Schritten beschreibt er den letzten Stand. stagekit macht daraus eine Grafik mit Beschreibung, deren Einzelbeschriftungen nicht mehr lose vorgelesen werden; Links und Knöpfe gehören deshalb nicht in eine beschriebene Zeichnung. `data-alt=""` kennzeichnet reine Zierde. Fotos und andere `<img>` tragen `alt`, eingebettete Seiten `title`. `review.py` nennt die Folien, auf denen etwas fehlt.

**Bilder, Begriffe und Tabellen.** Diese Formen ersetzen eigenes CSS im Deck. `pictures` und `captions` stehen direkt in der Folie, `terms`, `side-by-side` und `rows` in `.content`; Beispiele im Teil „pictures and tables“ von `examples/layouts/layouts.html`.

```html
<section class="slide photo-side"><h2>…</h2>    <!-- Foto rechts auf 64 % Höhe, der Text (48 px) bekommt genau den Platz daneben -->
  <img class="photo" src="img/…jpg" alt="…"><div class="photo-text">question?</div>
</section>

<div class="pictures">                          <!-- 2 bis 4 Bilder in einer Reihe, 5 bis 8 in zwei; data-fit="contain" zeigt Screenshots ganz -->
  <figure><img src="…" alt="…"><figcaption>name<span class="sub">role</span></figcaption></figure>
  <figure data-step="1">…</figure>
</div>

<div class="captions">                          <!-- Zeile unter .figure, .pictures oder .two, direkt in der Folie; je Schritt ersetzt die neue die alte -->
  <div>line at the start</div><div data-step="1">line from step 1 on</div>
</div>

<dl class="terms">                              <!-- Begriff und Erklärung; class="terms small" für 32 px -->
  <dt>symbol</dt><dd>one sign out of a set<span class="sub">a letter, a voltage</span></dd>
  <div data-step="1"><dt>code</dt><dd>from symbols to bits</dd></div>   <!-- ein Paar je Schritt -->
</dl>

<div class="side-by-side">…</div>               <!-- Blöcke nebeneinander, je so breit wie ihr Inhalt; .spread verteilt sie über die ganze Breite, .center richtet mittig aus. Gleich breite Spalten: .two -->

<table class="rows wide">                       <!-- Tabelle aus Wörtern: graue Kopfzeile, dünne Linien; Zellen .right und .mono -->
  <thead><tr><th>format</th><th class="right">size</th></tr></thead><tbody><tr><td>PNG</td><td class="right mono">2.1 MB</td></tr></tbody>
</table>
```

Bits, Codetabellen und Zahlen, die man Stelle für Stelle vergleicht, bleiben in `table.tt`; dessen Zellen nehmen `.left`, `.right` und `.prose` (Textschrift), die Tabelle `.wide` und `.large`. Schriftliche Addition setzt `table.sum`, mit `carries` für die Überträge in Bitgröße und `result` für die Zeile unter dem Strich.

**Signature-Layouts** (wann: `docs/design-rules.md`, „Signature-Layouts“; Beispiel: `examples/layouts/layouts.html`). Die Klasse an der Folie bestimmt die Form, stagekit setzt den Rest:

```html
<section class="slide number">                 <!-- eine Zahl in Anzeigegröße, zählt beim Weiterblättern hoch -->
  <div class="number-value">73 %</div>         <!-- data-count="off": nicht zählen (Jahreszahl, Code) -->
  <div class="number-text">of the bytes on the web arrive compressed</div>
  <div class="footnote">source: …</div>
</section>
<section class="slide quote">                  <!-- das Anführungszeichen setzt stagekit -->
  <blockquote>the purpose of computing is insight, not numbers.</blockquote>
  <div class="quote-by">richard hamming, 1962</div>
</section>
<section class="slide fullbleed">              <!-- Foto über die ganze Folie, Satz auf dem dunklen Band unten -->
  <img class="photo" src="img/…jpg" alt="…"><div class="photo-text">question?</div>
  <div class="footnote right">image: ai-generated (gpt-image-2.5-flare)</div>
</section>
<section class="slide timeline"><h2>…</h2>     <!-- höchstens sieben Ereignisse; das zuletzt gezeigte ist gelb -->
  <ol class="events">
    <li data-date="1838">morse code<span class="sub">short codes for frequent letters</span></li>
    <li data-date="1952" data-step="1">huffman</li>
  </ol>
</section>
<section class="slide compare"><h2>…</h2>      <!-- ohne h2 füllt die Ansicht die ganze Folie -->
  <div class="compare-view" data-stops="50 22 78" data-sweep>   <!-- Stellung je Aufbauschritt, in % von links -->
    <img src="img/original.jpg" alt="…" data-label="original, 2.1 mb">   <!-- links: vorher -->
    <img src="img/quality-4.jpg" alt="…" data-label="quality 4, 0.25 mb"> <!-- rechts: nachher -->
  </div>
</section>
<section class="slide checklist"><h2>…</h2>
  <ul class="checks">
    <li data-checked>läuft ohne Fehler</li>                  <!-- von Anfang an abgehakt -->
    <li data-check="1">jede Zelle hat eine Aufgabe<span class="sub">Zusatzzeile</span></li>  <!-- abgehakt in Schritt 1 -->
    <li>jemand anderes hat es gelesen</li>                  <!-- bleibt offen -->
  </ul>
</section>
```

`compare` legt zwei Bilder derselben Ansicht übereinander; links der Linie steht das erste, rechts das zweite. Statt Bildern gehen auch zwei Zeichnungen (`<div><svg>…</svg></div>`), die stagekit gleich groß übereinanderlegt. `data-stops` gibt je Aufbauschritt die Stellung der Linie an, beginnend mit Schritt 0; ein Schritt nach vorn gleitet dorthin, ein Sprung, die Druckansicht und der Export zeigen jede Stellung als eigene Seite. Im Vortrag lässt sich die Linie jederzeit mit der Maus ziehen, ohne dass die Folie weiterblättert. `data-sweep` lässt sie beim Erreichen der Folie einmal von selbst über das ganze Bild laufen und zur Stellung zurückkehren, mit R noch einmal (`data-sweep="6"`: sechs statt vier Sekunden). Eine Beschriftung, deren Seite zu schmal wird, blendet sich aus.

`checklist` setzt vor jeden Punkt ein Kästchen. `data-checked` hakt ihn von Anfang an ab, `data-check="2"` im zweiten Aufbauschritt, ohne beides bleibt er offen; ein Punkt kann zusätzlich mit `data-step` erst später erscheinen. Ein Haken, der beim Weiterblättern dazukommt, wird gezeichnet; Druckansicht und Export zeigen je Schritt den Stand. Im Vortrag hakt ein Klick auf einen Punkt ihn ab oder nimmt den Haken weg, ohne dass die Folie weiterblättert; beim nächsten Erreichen der Folie gilt wieder der Stand aus dem Markup. Ab sechs Punkten setzt stagekit den Text klein, mehr als acht meldet `review.py`.

Statt eines Kästchens kann ein Punkt ein Symbol tragen, das sagt, welche Art von Punkt er ist: `data-mark="pro"` (grünes Plus), `"con"` (rotes Minus), `"problem"` (roter Blitz), `"idea"` (blaue Glühbirne), `"caution"` (gelbes Warndreieck), `"stop"` (rotes Stoppschild), `"do"` (grüner Haken ohne Kästchen), `"dont"` (rotes Kreuz), `"question"` (gelbes Fragezeichen im Kreis), `"info"` (blaues „i“ im Kreis) oder `"goal"` (Zielscheibe in Textfarbe). Steht `data-mark` an der Liste, gilt es für alle ihre Punkte, und ein Punkt kann es mit seinem eigenen Wert überschreiben. Ein Punkt mit Symbol lässt sich nicht anklicken; erscheinen soll er wie jedes Element mit `data-step`. Kästchen und Symbol stehen mittig zum Text des Punkts, eine `.sub`-Zeile eingeschlossen.

Stehen zwei oder mehr `ul.checks` auf einer Folie, setzt stagekit sie nebeneinander, getrennt durch eine dünne Linie. `data-title` an einer Liste wird ihre Überschrift und nimmt die Farbe ihres Symbols an, und `data-step` an einer Liste lässt sie samt Überschrift im Aufbauschritt erscheinen. Sobald eine Liste mehr als fünf Punkte hat, setzt stagekit alle klein.

```html
<section class="slide checklist">
  <h2>lossy compression: worth it?</h2>
  <ul class="checks" data-mark="pro" data-title="for">
    <li>a tenth of the file size</li>
    <li>pages load faster</li>
  </ul>
  <ul class="checks" data-mark="con" data-title="against" data-step="1">
    <li>the detail is gone for good</li>
    <li data-mark="caution">every new save loses more</li>
  </ul>
</section>
```

Die Zahl zählt nur, wenn die Folie mit einem Schritt nach vorn erreicht wird; ein Sprung, ein frisches Laden, die Druckansicht und der Export zeigen den Endwert, ebenso bei reduzierter Bewegung. Trennzeichen und Einheit bleiben beim Zählen stehen (`1,250 kb`).

**Ausschnitte aus Screenshots und Dokumenten (`clippings`).** Jedes `figure` ergibt eine Spalte, zwei ergeben zwei gleich breite Spalten. Darin stehen ein bis drei Bilder in Lesereihenfolge: zwei untereinander, bei dreien unter dem großen Ausschnitt zwei kleine nebeneinander. Eine Beschriftung in `figcaption` ist freiwillig und kann die Jahreszahl oder den Messwert mit `b` betonen.

```html
<section class="slide clippings">
  <h2>Wie lange dauerte der zweite Versuch?</h2>
  <figure>
    <figcaption><b>Versuch 1</b> Aufbau</figcaption>
    <img src="img/aufbau.png" alt="Ein Sensor gegenüber der Lichtquelle">
  </figure>
  <figure data-step="1">
    <figcaption><b>Versuch 2</b> Messwerte</figcaption>
    <img src="img/bericht.png" data-crop="0 1270 840 414" data-tear="bottom"
         data-highlight="4.5 79 92 14" alt="Die Rate sank von 100 auf 20 Symbole pro Sekunde.">
  </figure>
  <div class="footnote">Quelle: Laborbericht</div>
</section>
```

- Ohne `data-crop` erscheint das ganze Bild; für einen Ausschnitt nennen die vier Werte Abstand von links, Abstand von oben, Breite und Höhe **in Pixeln des Originalbilds**. Weil der Zuschnitt nur die Ansicht betrifft und das ganze Bild im Deck liegt, gehören nur Bilder hinein, deren vollständiger Inhalt weitergegeben werden darf.
- `data-highlight` setzt den Textmarker mit denselben vier Angaben **in Prozent des sichtbaren Ausschnitts**, und er dreht sich mit dem Papier; ein Bild, das schon markiert ist, braucht das Attribut nicht. Fehlt bei `data-crop` oder `data-highlight` ein Wert, warnt `review.py`.
- `data-tear` benennt die gerissenen Kanten aus `top`, `right`, `bottom` und `left`, etwa `"top bottom"`; ohne Angabe reißen `"bottom right"`, und mit `"none"` bleiben alle Kanten gerade. `data-tilt="-1.5"` ersetzt die voreingestellte Neigung durch eine Gradzahl, `"0"` richtet den Ausschnitt gerade aus.
- `data-step` an `figure`, `figcaption` oder `img` steuert den Aufbau. Die Galerie in `examples/layouts/layouts.html` zeigt einen einzelnen Ausschnitt, das Hochschuldesign in `examples/hsos/hsos.html` fünf in zwei Spalten.

**Zwei Lehrbeispiele** stehen im letzten Teil von `examples/layouts/layouts.html`. Beide bauen auf einem `.content`-Block auf, und Texte wie Einheiten kommen aus dem Deck.

- `trace`: Den Quelltext in `<div class="code trace-code" data-language="python">` setzen, mit einem `<div>` je Zeile und einem leeren `<div></div>` für eine Leerzeile. Daneben steht `<div class="trace-states"><div data-line="0">Anfangszustand</div><div data-line="1">Zustand nach Zeile 1</div>…</div>`, wobei jeder weitere Zustand einen Frame erzeugt. `data-line` zählt die Zeilen ab eins einschließlich der Leerzeilen; die aktive Zeile trägt einen Rand und eine hinterlegte Fläche, und bei einer Schleife darf dieselbe Zeile mehrmals vorkommen. Die Galerie zeigt, wie eine Zeichnung auf den aktiven Zustand reagiert und eine Animation während einer Anweisung den Zeitverlauf darstellt.
- `readings`: Der gemeinsame Wert steht in `.given`, darunter in `<div class="reading-list">` je Lesart ein Block mit `data-step="1"`, `data-step="2"` usw., dessen Konvention in `<span class="cue">…</span>` steht. Frühere Lesarten bleiben sichtbar.

**Syntaxhervorhebung.** Jeder normale Codeblock und auch `.code.figcode` kann `data-language="python"` oder `data-language="r"` tragen; stagekit färbt dann offline Schlüsselwörter, Zeichenketten, Kommentare, Zahlen und Funktionsaufrufe, in mehrzeiligem Text ebenso wie mit einem `<div>` je Zeile. Eigene Markierungen mit `.hl` bleiben erhalten, und der Kopierknopf übernimmt den Quelltext samt Einrückung. Bei `trace` ist das Kopiersymbol auch im PDF sichtbar, kopiert wird in der HTML-Fassung.

Bei gesetztem `data-language` erscheint der Sprachname standardmäßig am Codeblock, auch bei `trace` und im Codefenster einer Abbildung. `data-hide-language` blendet die Beschriftung für diesen Block aus, während die Syntaxfarben bleiben; der Kopierknopf übernimmt in jedem Fall nur den Quelltext.

```html
<div class="code" data-language="python">print("Hallo")</div>
<div class="code" data-language="r" data-hide-language>mean(c(2, 4))</div>
```

Live-Abfrage (braucht `data-live-url` am `div.deck`):

```html
<section class="slide poll" data-poll="byte-values">
  <div class="poll-q">how many different values can one byte hold?</div>
  <ol class="poll-opts"><li>8</li><li>16</li><li data-correct>256</li><li>no idea</li></ol>
  <aside class="notes">…</aside>
</section>
```

- **Ablauf:** Schritt 0 öffnet die Frage, Schritt 1 schließt sie und zeigt die Balken. Mit `data-correct` ist es ein „quick quiz“, das in einem weiteren Schritt die richtige Antwort grün zeigt, ohne ein „quick poll“. QR-Code, Code der Sitzung und Zähler baut stagekit.
- **Am `div.deck`:** `data-live-url` ist die Adresse des Servers, `data-live-series` der Name des Fragensets (Standard: Dateiname), `data-live-module` wahlweise der Kurzname des Moduls (`dup`), unter dessen jüngstem Kurs der Server die Sitzung ablegt.
- **Tasten am Vortragsrechner:** **L** hinterlegt den Admin-Schlüssel im Browser (localStorage), **C** beginnt eine neue Sitzung. Ein sechsstelliger Code gilt für den Tag. Ohne Schlüssel zeigt die Folie nur, was der Server hat; Druckansicht und PDF gehen nicht ins Netz und zeigen den allgemeinen QR-Code.
- **Schnittstelle des Servers** (Referenz `winf-hsos/classroom-live`): `POST /api/live/sessions` (`{series, title, module}`) → `{code}`, `POST /api/live/sets`, `POST /api/live/{code}/open`, `POST /api/live/{code}/close/{id}`, `GET /api/live/{code}/results/{id}` → `{state, counts, total}`, `GET /api/live/{code}/qr.svg`, `GET /api/live/qr.svg`; Admin-Aufrufe mit dem Kopf `X-Admin-Key`, CORS offen für `/api/live`.

**Mauszeiger beim Vortrag.** Taste **M** schaltet reihum: normaler Zeiger, Laserpointer (roter Leuchtpunkt; mit gedrückter Maustaste zeichnet er eine Spur, die nach gut drei Sekunden verblasst) und ausgeblendet, für einen Presenter mit eigenem Laserpointer. Der Browser merkt sich den Modus je Deck. Über eingebetteten Seiten gilt deren eigener Zeiger, im PDF erscheint nichts davon.

## Diagramme (d.chart)

`d.chart(spec)` zeichnet Balken aus Daten in den Farben und Größen des Themes und wechselt zwischen **Zuständen**, einer je Aufbauschritt. Ein Zustand nennt nur, was sich ändert; alles andere übernimmt er vom vorigen. Die Übergänge laufen über `anim.js` (laden wie bei Animationen), deshalb gelten Export, PDF-Seiten, ← und Sprünge wie dort. Wann: `docs/design-rules.md`, „Diagramme“. Beispiel: `examples/charts/`.

```js
const c = d.chart({
  type: "bar",                       // "bar" (Säulen) oder "hbar" (Zeilen: lange Beschriftungen, Rangfolgen)
  width: 1680, height: 760,          // Fläche in Zeichnungseinheiten, dazu optional x, y
  labels: ["21/22", "22/23", "23/24", "24/25", "25/26", "26/27"],
  series: [{ name: "business informatics", values: [31, 28, 24, 21, 7, 10] },
           { name: "all programmes", values: [30, 30, 29, 27, 24, 22] }],   // eine Reihe: values: [...]
  unit: " %",                        // an Wertbeschriftungen; dazu min, max, decimals, pad, accent, morph
  states: [
    { show: [] },                                                        // Zustand 0: leere Achse
    { show: ["business informatics"] },                                  // Schritt 1: Balken wachsen
    { highlight: ["26/27"], note: { at: "26/27", text: "first rise" } }, // Schritt 2: die Aussage
    { show: ["business informatics", "all programmes"], note: null },    // Schritt 3: Vergleich
    { zoom: [0, 12] },                                                   // Schritt 4: Ausschnitt
  ],
});
el("fig-enrol").innerHTML = d.svg(1680, 760, c.svg());   // c.svg(k) zeichnet Zustand k
c.steps("fig-enrol");                                    // je Zustand ein Abschnitt; Optionen wie d.anim, dazu dur
```

| Zustand | Wirkung |
|---|---|
| `show: [namen]` | sichtbare Reihen; eine neue wächst aus der Grundlinie, die anderen rücken zusammen |
| `highlight: [labels]` | diese Balken in der Teilfarbe, die übrigen treten zurück; ihre Werte stehen dabei |
| `focus: "name"` | eine ganze Reihe in der Teilfarbe |
| `values: "all" \| "highlight" \| "none"` | Wertbeschriftungen; ohne Angabe nur bei `highlight` und `focus` |
| `note: { at, text }` | ein kurzer Satz über (Säulen) bzw. hinter (Zeilen) einem Balken; `null` nimmt ihn weg |
| `zoom: [min, max]` | Ausschnitt der Werteachse; Gitterlinien gleiten mit, höhere Balken enden oben an der Fläche |
| `sort: "desc" \| "asc" \| null` | ordnet nach der ersten sichtbaren Reihe; die Balken wandern an ihren Platz |

**Bewertungsskalen (`type: "likert"`)** zeigen je Aussage einen Balken, der in die Antwortstufen einer Skala geteilt ist. Die neutrale Mitte liegt für alle Zeilen auf einer gemeinsamen Linie, die zustimmenden Stufen laufen in zwei Stärken der Teilfarbe nach links, die ablehnenden in Grautönen nach rechts. Jedes Segment trägt seine Anzahl, wo sie hineinpasst, und rechts stehen Median, Mittelwert und n (`stats: false` nimmt die Spalte weg).

```js
const r = d.chart({
  type: "likert", width: 1680,                   // Höhe ergibt sich aus der Zeilenzahl: r.height
  steps: ["1 fully agree", "2", "3", "4", "5 not at all"],   // Legende; Stufe 1 ist die stärkste Zustimmung
  labels: ["clear structure", "up-to-date content"],
  counts: [[13, 4, 0, 2, 2], [12, 4, 1, 0, 4]],  // je Aussage die Anzahl je Stufe
  states: [{}, { sort: "desc" }, { highlight: ["up-to-date content"] }],
});
el("fig-rating").innerHTML = d.svg(1680, r.height, r.svg());
r.steps("fig-rating");
```

Zustände bei `likert`: `sort: "desc"` stellt die Aussagen mit der meisten Zustimmung nach oben (bei Gleichstand die mit dem kleineren Mittelwert), `"asc"` umgekehrt, `null` lässt die eingegebene Reihenfolge; `highlight: [labels]` lässt die übrigen Zeilen zurücktreten; `values: "none"` nimmt die Anzahlen aus den Segmenten. Eine Skala mit gerader Stufenzahl hat keine neutrale Mitte, die Linie liegt dann zwischen Zustimmung und Ablehnung. Bei `lang="de"` heißen die Spalten „Median“ und „Mittelwert · n“, Zahlen stehen mit Komma.

Mehrere Reihen bekommen ihre Namen als farbige Wörter über der Fläche statt einer Legende mit Kästchen. `morph: "enrol"` gibt jedem Balken `data-morph="enrol-<label>"` für Magic Move auf die nächste Folie. Ohne `anim.js` zeichnet `c.svg(k)` jeden Zustand statisch, etwa für eine Abbildung auf einer Webseite.

## Animationen (anim.js)

Eine Animation gehört zu einer Zeichnung und besteht aus Abschnitten. Jeder Abschnitt endet in einem Zwischenstand, der ein Aufbauschritt der Folie ist (Frame, PDF-Seite, Bild im Kontaktbogen). Im Vortrag spielt → den Weg zum nächsten Zwischenstand ab; ← und jeder Sprung zeigen den Zwischenstand sofort. Wann animiert wird, steht in `docs/design-rules.md` („Aufbau, Animation, Magic Move“).

```html
<script src="…/stagekit/draw.js"></script>
<script src="…/stagekit/anim.js"></script>   <!-- zwischen draw.js und deck.js -->
<script src="deck.js"></script>
<script src="…/stagekit/stagekit.js"></script>
```

```js
const d = window.draw;
el("fig-net").innerHTML = d.svg(1680, 600,
  d.g("link", d.line(240, 300, 1440, 300)),                     // d.g benennt, was sich ändert
  d.g("route", d.line(334, 300, 1346, 300, { color: "none" })), // unsichtbarer Weg für along
  d.g("packet", d.box(244, 272, 180, 56, "request")),           // steht am Anfang der Route
  d.g("time", d.label(840, 540, "0 ms", { anchor: "middle" })));
const a = d.anim("fig-net");                  // { auto, gap, autostart, first, back }
a.step(a.draw("link"), a.show("packet"));     // Abschnitt 1: nacheinander
a.step(a.along("packet", "route"), a.hold(),  // Abschnitt 2: hält, bis → kommt
       a.count("time", 42, { suffix: " ms" }));
a.step(a.camera([1000, 140, 672, 240]));      // Abschnitt 3: Kamerafahrt (viewBox)
```

| Baustein | Wirkung |
|---|---|
| `show(t)` / `hide(t)` | einblenden (beginnt unsichtbar) / ausblenden |
| `draw(t)` | Linien und Rahmen zeichnen sich (beginnt ungezeichnet), Text und Pfeilspitzen erscheinen am Ende |
| `move(t, dx, dy)` / `moveTo(t, x, y)` | verschieben um / Mitte nach x, y |
| `along(t, weg, { reverse })` | Mitte folgt einer Linie oder einem Pfad |
| `scale(t, s)` / `rotate(t, grad)` | um die eigene Mitte |
| `color(t, farbe, { part })` | `part`: `"stroke"` (Rahmen, Standard), `"fill"` oder `"text"`; Farbnamen des Themes (`"yellow"`) |
| `count(t, bis, { from, decimals, prefix, suffix })` | zählt die Zahl in einem Text hoch |
| `pulse(t, { times })` / `swap(alt, neu)` | kurz größer und zurück / überblenden |
| `camera([x, y, w, h])` | Zoom und Schwenk über die viewBox der Zeichnung |
| `value(name, bis)` / `painter(name, fn)` | eine Zahl (Start 0), aus der `fn(wert)` einen Teil selbst neu zeichnet; so arbeitet `d.chart()` |
| `set(t, { opacity, x, y, scale, rotate, draw, idle })` | Startzustand ausdrücklich setzen; `idle: "pulse"` (oder `{ kind, … }`) bewegt t schon im Zwischenstand 0 |
| `idle(t, art, o)` / `still(t, art)` | ab hier Bewegung im Leerlauf / beenden (ohne `art` alle von t), siehe unten |
| `wait(ms)` / `hold()` | Pause / anhalten bis → (halbautomatisch) |
| `par(…)` / `seq(…)` | gleichzeitig / nacheinander (Standard in `step`) |

Gemeinsame Optionen: `dur` in ms (Standard 800), `ease`: `"inOut"` (Standard), `"in"`, `"out"`, `"linear"`. Ziele sind Namen aus `d.g(name, …)` oder CSS-Selektoren innerhalb der Zeichnung. Bilder kommen mit `d.image(x, y, w, h, "img/…jpg", { fit })` in die Zeichnung; ein freigestelltes Objekt als PNG (`image.py --transparent`) lässt sich wie jede Gruppe bewegen, drehen und skalieren.

Optionen der Animation: `auto: true` lässt die Abschnitte nach dem ersten → von selbst aufeinander folgen, mit `gap` ms Pause (Standard 600); `autostart: true` startet den ersten Abschnitt beim Betreten der Folie; `first` ist der Aufbauschritt des ersten Abschnitts (Standard 1), damit andere `data-step`-Elemente der Folie mit einem Abschnitt zusammen erscheinen können; `back: "play"` lässt ← den Abschnitt rückwärts abspielen statt zum vorigen Zwischenstand zu springen, in `backSpeed`-fachem Tempo (Standard 2).

**Bewegung zwischen zwei Klicks prüfen.** `python tools/export.py <deck>.html --motion N` nimmt den Abschnitt auf, dessen Endstand Frame N ist. `motion.png` zeigt Anfang, zeitliche Mitte und Ende. Daneben liegen `start.png`, `midpoint.png` und `end.png` in voller Auflösung. Die Ausgabe liegt wie die Framevorschau in einem eigenen Ordner unter `export-preview/`. Wartezeit an einem manuellen Halt zählt nicht zur Dauer. Für einen gezielten Zeitpunkt im Browser `?slide=N&anim-t=0.3` verwenden.

**Bewegung im Leerlauf** läuft weiter, solange die Zeichnung an einem Zwischenstand oder Haltepunkt wartet, bis `still(t)` sie beendet:

| Art | Wirkung | Optionen |
|---|---|---|
| `"pulse"` | wird ruhig größer und kleiner | `to` (Standard 1,06), `period` in ms (1600) |
| `"blink"` | wird blasser und wieder voll | `min` (Deckkraft, Standard 0,35), `period` (1600) |
| `"flow"` | Striche wandern die Linie entlang, für Leitungen und Datenwege | `dash`, `gap` (je 12), `speed` pro Sekunde (80), `reverse` |

```js
a.step(a.draw("link"), a.show("packet"), a.idle("packet", "pulse"));   // wartet pulsierend auf →
a.step(a.still("packet"), a.along("packet", "route"), a.idle("link", "flow"));
```

`flow` strichelt nur Linien und Pfade der Gruppe; Kästen, Punkte, Pfeilspitzen und Text bleiben ganz. Die Bewegung läuft nur auf der Folie, die gerade gezeigt wird. Im Druck, im Export, im Selbsttest (Chrome headless), mit `?anim-t` und bei der Systemeinstellung „Bewegung reduzieren“ steht sie still: `pulse` und `blink` zeigen dann die Zeichnung unverändert, `flow` eine gestrichelte Linie. Technisch legt sie um jedes Ziel eine Gruppe `<g class="sk-idle">` und bewegt diese, deshalb verträgt sie sich mit allen Bausteinen oben.

Bedienung: → spielt den nächsten Abschnitt; läuft einer, springt er an sein Ende oder an den nächsten Haltepunkt; wartet er an einem Haltepunkt, läuft er weiter. ← zeigt den vorigen Zwischenstand, mit `back: "play"` spult es den Abschnitt dorthin zurück (auch aus einem laufenden Abschnitt heraus), und ein zweites ← springt sofort. **R** spielt die Animation der Folie von vorn. Das Notizfenster zeigt den Stand („animation 2/3 waiting“). `?anim-t=0.3` zeigt beim Laden den Abschnitt des Frames zu 30 % (für Tests). Eine Zeichnung mit Animation wird einmal beim Laden gezeichnet und nicht über `data-on-step` neu geschrieben.

Die [Galerie nach Lernziel](../examples/animations/guide.html) zeigt drei Bildfolgen mit Code und verlinkt direkt in die spielbaren Beispiele.

## Vorlage style.toml

Nach jeder Änderung die `theme.css` der Decks neu erzeugen: `python <stagekit>/tools/theme.py style.toml <ordner>/theme.css`.

```toml
[colors]
background = "000000"
white = "FFFFFF"
gray_light = "B6BEC6"
gray = "7D868F"
gray_dark = "4A5259"
blue = "009EE3"
green = "4ADE80"
yellow = "FFD23F"
red = "FF4D6D"

[fonts]
text = "Arial"
code = "Roboto Mono"

[sizes]
large = 40
normal = 24
small = 16
tiny = 10

[stagekit]
language = "en"    # Sprache aller Folien, auch der Beispiele; einmal festgelegt
lowercase = true   # optional; ohne Angabe: ja bei "en", nein bei "de"
margin = 120
preset = "hsos"    # optional: Grundlage aus themes/<name>.toml, diese Datei gilt darüber
logo = "logo.svg"  # optional: Logo oben rechts (SVG oder PNG, relativ zur toml); false schaltet es ab
logo_height = 56   # optional: Höhe des Logos in px
```

**Vorlagen.** `themes/` enthält fertige Designs als `style.toml`, bisher `hsos.toml`: das Design der Hochschule Osnabrück mit hellem Grund, Roboto und dem Hochschullogo oben rechts. Ein Projekt übernimmt eine Vorlage mit `preset = "hsos"` unter `[stagekit]` und ändert darüber nur, was abweicht, etwa die Sprache oder eine Farbe; `logo = false` nimmt das Logo weg. Ein neues Projekt ohne `style.toml` beginnt mit `python <stagekit>/tools/new_deck.py slides/<name> --theme hsos`. Die Farben behalten auf hellem Grund ihre Rollen: `white` ist die Textfarbe, `background` der Grund, die Akzente sind dunkler, damit sie auf Weiß lesbar bleiben. Dunkle Bänder (Vollbildfoto, `compare` ohne Überschrift) behalten weiße Schrift. Das Logo erscheint auf jeder Folie außer `fullbleed` und `compare` ohne Überschrift; die Knöpfe einer `figcode` rücken links daneben. `theme.py` schreibt das Logo als Daten-URI in die `theme.css`, sie bleibt also eine Datei und funktioniert, wo immer Deck und Framework liegen.
