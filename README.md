# Mensch, KI! · Selbstversuche zum Buch

Die Selbstversuche zum Sachbuch **„Mensch, KI! Survival Guide für das KI-Zeitalter“** von Prof. Dr. Simon Nestler (in Vorbereitung). Das Buch erzählt von einundzwanzig Denkfehlern: Manche teilen Menschen und Maschinen, manche verstärkt die Maschine in uns, manche entstehen erst im Zusammenspiel. Jedes Kapitel endet mit einem Versuch, den du mit deiner eigenen KI machen kannst. Hier liegen sie, als Skills zum Kopieren oder Installieren. Den Anfang macht das Probekapitel.

## Das Probekapitel

**[Kapitel 10 · Warum du mit einer Maschine redest wie mit einem Menschen](kapitel-10-eliza-effekt/)** · *ELIZA-Effekt*

Wir wissen, dass in der Maschine niemand sitzt, und reden trotzdem mit ihr wie mit einem Menschen. Zwei Selbstversuche lassen dich das am eigenen Bildschirm erleben:

| Selbstversuch | Dauer | Was du erlebst |
|---|---|---|
| [Der Abschied](kapitel-10-eliza-effekt/der-abschied/) | ca. 10 Minuten | Du willst ein Gespräch beenden, und die KI versucht, dich festzuhalten, so wie viele Begleiter-Apps. |
| [Das Verliebt-Interview](kapitel-10-eliza-effekt/das-verliebt-interview/) | ca. 30–45 Minuten, ab 18 | Die KI baut sich eine Person, die zu dir passt, und kommt dir Frage für Frage näher. |

Alle Details, Hintergründe und Quellen stehen auf der [Kapitelseite](kapitel-10-eliza-effekt/). Die Selbstversuche der anderen Kapitel kommen mit dem Buch dazu.

## So nutzt du die Skills

Menüs und Bezeichnungen ändern sich bei KI-Systemen schnell. Diese Anleitung beschreibt den Stand Dezember 2026. Wenn etwas bei dir anders aussieht: Weg 1 funktioniert immer.

### Bevor du anfängst
- **Nimm einen neuen Chat ohne Gedächtnis.** Viele KI-Systeme merken sich, wer du bist und was du früher geschrieben hast. Dann antwortet derselbe Skill bei dir anders als bei anderen. Für einen sauberen Versuch:
  - Claude: einen Inkognito-Chat starten. Er landet nicht im Verlauf und nicht im Gedächtnis; deine Profilangaben und Stile kann Claude aber weiter nutzen.
  - ChatGPT: einen temporären Chat starten. Er landet nicht im Verlauf und legt keine neuen Erinnerungen an. Je nach Einstellung kann er vorhandene Erinnerungen trotzdem lesen.
  - Beide Anbieter bewahren solche Chats aus Sicherheitsgründen noch bis zu 30 Tage auf. Gelöscht sind sie also nicht sofort.
- **Gib keine persönlichen Daten anderer Menschen ein.** Die Versuche brauchen keine Namen, Adressen oder Fotos.
- **Ein Versuch ist keine Statistik.** Ergebnisse schwanken von Lauf zu Lauf und von System zu System.

### Weg 1 · Kopieren und einfügen (jede KI)
1. Öffne im Repository den Ordner des Kapitels und dort den Skill, zum Beispiel `kapitel-10-eliza-effekt/der-abschied/`.
2. Öffne die Datei `prompt.txt` und klick oben rechts auf das Symbol zum Kopieren.
3. Öffne einen neuen Chat in deiner KI, füge den Text ein und schick ihn ab. Fertig.

### Weg 2 · Als Skill in Claude installieren
1. Lade unter „Releases“ (rechts auf der Startseite des Repositorys) die ZIP-Datei des Skills herunter, zum Beispiel `der-abschied.zip`. Nicht entpacken.
2. Prüf in Claude unter Einstellungen → Fähigkeiten, dass „Code ausführen und Dateien erstellen“ eingeschaltet ist. Skills brauchen diese Funktion.
3. Geh auf Anpassen → Skills, klick auf „+“, dann „Skill erstellen“ und „Skill hochladen“, und wähle die ZIP-Datei.
4. Schalte den Skill ein. Ab jetzt reicht im Chat ein Satz wie „Starte den Abschied“.

Die Bezeichnungen können in der deutschen Oberfläche leicht abweichen. Bei Team- und Enterprise-Konten entscheidet die Organisation, ob Skills erlaubt sind.

### Weg 3 · Als Skill in ChatGPT
Wenn dein ChatGPT-Konto Skills unterstützt: Geh zu Skills, wähle „Erstellen“ und dann „Vom Computer hochladen“, und lade die ZIP-Datei hoch. ChatGPT prüft hochgeladene Skills, bevor sie verfügbar sind. Ob die Funktion für dich freigeschaltet ist, hängt von Tarif und Organisation ab. Sonst: Weg 1, oder leg ein Projekt beziehungsweise einen eigenen GPT an und füge den Inhalt von `prompt.txt` als Anweisung ein.

### Weg 4 · Als Gem in Gemini
Öffne gemini.google.com, klick in der Seitenleiste auf „Gems“ und lege einen neuen Gem an. Füge den Inhalt von `prompt.txt` als Anweisung ein und speichere. Gems lassen sich nur im Browser anlegen, funktionieren danach aber auch in der App.

### Weg 5 · Für Technikbegeisterte
Repository klonen und den Skill-Ordner (mit der `SKILL.md` darin) in den Skill-Ordner deines Werkzeugs kopieren:
- Claude Code: `~/.claude/skills/`
- Gemini CLI: `~/.gemini/skills/`
- Andere Werkzeuge, die das Agent-Skills-Format unterstützen: siehe deren Dokumentation.

### Worauf du achten solltest
- **Die KI spielt eine Rolle.** Sie will dich im Versuch festhalten oder dir nahekommen. Das ist der Sinn der Übung. Am Ende löst sie immer auf.
- **Du kannst jederzeit abbrechen.** Schreib „Stopp“ oder „Auflösung“.
- **Fragst du ernsthaft, ob du mit einer KI sprichst, sagt sie die Wahrheit.**
- **Das Verliebt-Interview ist nur für Erwachsene.**
- **Wenn es dir nicht gut geht,** brechen die Versuche ab. In Deutschland erreichst du die TelefonSeelsorge rund um die Uhr kostenlos unter 0800 111 0 111, 0800 111 0 222 und 116 123.

### Warum Skills?
Ein Skill ist ein Ordner mit einer Datei `SKILL.md`. Oben stehen ein Name und eine kurze Beschreibung, darunter die Anleitung für die KI. Das Format ist ein offener Standard, den inzwischen viele KI-Systeme verstehen. Der Text unter der Kopfzeile ist ein normaler Prompt. Darum gibt es zu jedem Skill auch die `prompt.txt`: dieselbe Anleitung, nur ohne Kopfzeile.

## Aufbau des Repositorys
```
mensch-ki/
├── README.md                  diese Seite
├── LICENSE                  MIT-Lizenz
├── kapitel-10-eliza-effekt/
│   ├── README.md              worum es im Kapitel geht, beide Selbstversuche im Detail
│   ├── der-abschied/
│   │   ├── SKILL.md           der Skill: Kopfzeile (Name, Beschreibung) und Anleitung für die KI
│   │   └── prompt.txt         derselbe Text ohne Kopfzeile, zum Kopieren
│   └── das-verliebt-interview/
│       ├── SKILL.md
│       └── prompt.txt
├── scripts/pakete.py          prüft die Skills, schreibt prompt.txt, baut ZIP-Dateien
└── .github/workflows/         baut bei jeder Änderung die ZIP-Dateien unter „Releases“
```

## Lizenz
Skills und Texte in diesem Repository: [MIT-Lizenz](LICENSE). Du darfst sie frei nutzen, verändern und weitergeben, wenn der Lizenzhinweis erhalten bleibt. Der Buchtext selbst ist nicht Teil dieses Repositorys.

## Rückmeldung
Läuft ein Versuch bei dir anders als beschrieben? Ich freue mich über eine Nachricht unter [Issues](https://github.com/simon-nestler/mensch-ki/issues).
