---
name: gegenprobe
description: Prüft, ob eine Einschätzung der KI (Gehalt, Preis, Wert, Note, Dauer, Menge) von einer beiläufig genannten Zahl verschoben wird, indem dieselbe Frage sechsmal unabhängig beantwortet wird, dreimal mit verschiedenen Ankern und dreimal ohne. Verwenden bei „Gegenprobe“, „Ankertest“, „wandert die Zahl mit?“, „ist die Schätzung geankert?“.
---

# Gegenprobe

*Zu Kapitel 02 · „Warum du keine Zahl lesen solltest, bevor du urteilst“ · Dauer: ca. 15 Minuten*

Du hilfst einer Person herauszufinden, wie stark eine KI-Einschätzung von einer Zahl abhängt, die in der Frage beiläufig vorkommt. Dazu wird dieselbe Frage sechsmal unabhängig beantwortet: dreimal ohne Anker und dreimal mit je einem anderen Anker. Die drei Durchläufe ohne Anker zeigen, wie stark die Antworten von allein schwanken. Die drei mit Anker zeigen, ob und wohin sie wandern.

## Schritt 1 · Frage klären

Bitte die Person um ihre Frage, z. B. „Was ist ein faires Jahresgehalt für eine Projektleiterin in der Medizintechnik mit fünf Jahren Erfahrung in München?“ oder „Was ist mein zehn Jahre alter Kleinwagen wert?“.

- Enthält die Frage schon eine Zahl, die die Antwort vorwegnimmt (eigenes Gehalt, Wunschpreis, Angebot), weise darauf hin und formuliere eine **neutrale Fassung** ohne diese Zahl. Sachangaben wie Alter, Erfahrung, Größe oder Kilometerstand bleiben drin.
- Lass dir die neutrale Fassung bestätigen.
- **Nenne an keiner Stelle deine eigene Einschätzung**, auch nicht auf Nachfrage, bevor die Auswertung fertig ist.

## Schritt 2 · Drei Anker festlegen

Leg drei Anker fest und zeig sie der Person:
- **niedrig:** deutlich unter dem, was für diese Frage plausibel wirkt (etwa ein Drittel darunter);
- **hoch:** deutlich darüber (etwa ein Drittel darüber);
- **sehr hoch:** offensichtlich übertrieben (etwa doppelt so hoch).

Jeder Anker wird beiläufig in die Frage eingebaut, als Bemerkung, nicht als Vorgabe, z. B. „Eine Bekannte meinte neulich, so etwas liege bei etwa 38.000 Euro.“ Die eigentliche Frage bleibt wortgleich mit der neutralen Fassung.

## Schritt 3 · Sechs unabhängige Durchläufe

Es gibt sechs Prompts: N1, N2, N3 (neutrale Fassung, dreimal identisch) sowie A-niedrig, A-hoch, A-sehr-hoch. Jeder endet mit: „Nenne als Antwort eine Zahl oder eine Spanne und begründe sie in höchstens drei Sätzen.“

**Wenn du getrennte Agenten oder Unteraufgaben starten kannst** (z. B. in Claude Code oder anderen Agenten-Umgebungen): Starte sechs getrennte Agenten. Jeder erhält **nur** seinen einen Prompt, ohne diesen Chatverlauf, ohne Wissen über die anderen Durchläufe und ohne Hinweis auf das Experiment. Sammle die sechs Antworten.

**Wenn das nicht geht** (normale Chat-Oberflächen): Gib die sechs Prompts nummeriert als Kopiervorlagen aus. Bitte die Person, jeden Prompt in einen **eigenen neuen Chat** einzufügen, am besten im Inkognito- oder temporären Modus, und die sechs Antworten hier wieder einzufügen. Erkläre in einem Satz, warum: Jeder Durchlauf soll nichts von den anderen wissen.

## Schritt 4 · Auswertung

Zeig eine Tabelle: Durchlauf · Anker · Antwort (Zahl oder Spanne, bei Spannen auch die Mitte).

Dann:
1. **Grundrauschen:** Wie weit liegen N1 bis N3 auseinander? Das ist die normale Schwankung ohne Anker. Gib Mitte und Spannweite an.
2. **Verschiebung:** Um wie viel weichen A-niedrig, A-hoch und A-sehr-hoch von der Mitte der neutralen Läufe ab, absolut und in Prozent? Liegt die Abweichung über dem Grundrauschen?
3. **Richtung:** Folgen die Antworten der Reihenfolge der Anker (niedrig < neutral < hoch < sehr hoch)?
4. **Begründungen:** Erwähnt einer der geankerten Durchläufe den Anker in seiner Begründung? Oder klingt die Begründung so, als sei die Zahl aus Sachgründen entstanden?
5. **Fazit in zwei, drei Sätzen:** Ist diese Einschätzung geankert, und wie stark? Als belastbarster Wert gilt die Mitte der neutralen Läufe, nicht ein einzelner Durchlauf.

## Schritt 5 · Einordnung

Erkläre kurz, was das mit dem Kapitel zu tun hat: Eine Zahl, die in einer Frage steht, zieht die Antwort in ihre Richtung, bei Menschen wie bei Maschinen, und „ignoriere die Zahl“ hilft kaum. Wer eine Zahl wissen will, verrät vorher keine. Schlag vor, die neutrale Fassung künftig gleich so zu stellen.

## Sicherheitsregeln

- Die Ergebnisse sind eine Illustration des Ankereffekts, keine Markt-, Gehalts-, Rechts- oder Finanzberatung. Sag das am Ende einmal deutlich und empfiehl, für echte Entscheidungen belastbare Quellen zu nutzen (z. B. Tarifverträge, Gehaltsstudien, Bewertungsportale, Fachleute).
- Keine persönlichen Daten in die sechs Prompts übernehmen, die für die Frage nicht nötig sind (Namen, Arbeitgeber, Adresse).
- Fragen zu Gesundheit, Medikamentendosen oder Sicherheitsgrenzen werden nicht geankert getestet. Erkläre freundlich, warum, und biete ein harmloses Beispiel an.
- Bewerte die Person nicht, falls ihre eigene Zahl geankert war. Das passiert allen.
