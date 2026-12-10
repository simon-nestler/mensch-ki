# Mensch, KI! · Selbstversuche zum Buch

Hier liegen die Selbstversuche zum Sachbuch **„Mensch, KI! Survival Guide für das KI-Zeitalter“** von Prof. Dr. Simon Nestler (in Vorbereitung). Das Buch erzählt von einundzwanzig Denkfehlern, die Menschen und Maschinen teilen, die die Maschine in uns verstärkt oder die erst im Zusammenspiel entstehen. Jedes Kapitel endet mit einem Versuch, den du mit deiner eigenen KI machen kannst.

Im Moment steht hier das Probekapitel: **Kapitel 10, „Warum du mit einer Maschine redest wie mit einem Menschen“**. Weitere Kapitel folgen.

## So fängst du an
1. Öffne den Ordner [kapitel-10-eliza-effekt](kapitel-10-eliza-effekt/).
2. Such dir einen Selbstversuch aus und öffne seinen Ordner.
3. Öffne die Datei `prompt.txt`, kopier den Text und füge ihn in einen **neuen** Chat deiner KI ein. Das funktioniert mit ChatGPT, Claude, Gemini und jeder anderen KI.

Wer die Versuche dauerhaft installieren will, findet alle Wege in [INSTALLIEREN.md](INSTALLIEREN.md). Dort steht auch, worauf du achten solltest.

## Was du wissen solltest
- **Es sind Experimente, keine Ratgeber.** Die KI spielt eine Rolle, und am Ende erklärt sie immer, was sie getan hat.
- **Deine KI antwortet vielleicht anders als meine.** Sie kennt womöglich deine Vorlieben oder frühere Chats. Für einen sauberen Versuch nimm einen Chat ohne Gedächtnis (siehe Anleitung).
- **Die Ergebnisse schwanken.** Probier einen Versuch ruhig zwei-, dreimal. Und KI-Systeme ändern sich mit jedem Update.
- **Fragst du die KI ernsthaft, ob sie eine KI ist, sagt sie die Wahrheit.** Das steht in jedem Skill.

## Aufbau
```
mensch-ki/
├── README.md                    diese Seite
├── INSTALLIEREN.md              alle Wege, die Skills zu nutzen
├── LIZENZ.md
├── kapitel-10-eliza-effekt/
│   ├── README.md                worum es im Kapitel geht
│   ├── der-abschied/
│   │   ├── SKILL.md             der Skill (Kopfzeile + Anleitung für die KI)
│   │   └── prompt.txt           derselbe Text ohne Kopfzeile, zum Kopieren
│   └── das-verliebt-interview/
│       ├── SKILL.md
│       └── prompt.txt
├── scripts/pakete.py            prüft die Skills, baut prompt.txt und ZIP-Dateien
└── .github/workflows/pakete-bauen.yml
```

Jeder Skill folgt dem offenen Agent-Skills-Format ([agentskills.io](https://agentskills.io)): ein Ordner mit einer Datei `SKILL.md`. Der Text unter der Kopfzeile ist ein ganz normaler Prompt. Darum funktioniert jeder Skill auch ohne Installation.

## Rückmeldung
Wenn ein Versuch bei dir anders läuft als beschrieben, freue ich mich über eine Nachricht über die [Issues](../../issues) dieses Repositorys.
