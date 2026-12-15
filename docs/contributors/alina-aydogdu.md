# Alina Aydogdu

## Meta-Goals

### Target grade

Mein Ziel ist es, in diesem Modul eine Note zwischen 1,0 und 1,7 zu erreichen. Dafür möchte ich mich aktiv am Projekt beteiligen, meine Aufgaben gewissenhaft erledigen und die Inhalte sowohl theoretisch als auch praktisch besser verstehen.

### Personal goals

Ich möchte meine Kenntnisse in Python und Flask erweitern und mehr praktische Erfahrungen bei der Entwicklung einer Webanwendung sammeln. Dabei ist es mir wichtig, die verschiedenen Funktionen und Abläufe besser zu verstehen und zunehmend selbstständig programmieren zu können.

Außerdem möchte ich lernen, wie man eine Webanwendung strukturiert aufbaut und wie Frontend, Backend und Datenbank miteinander verbunden sind. Besonders interessiert mich, wie die einzelnen Komponenten zusammenarbeiten und wie man diese sinnvoll umsetzt.

Ein weiteres Ziel ist es, meine Fähigkeiten im Umgang mit Git und GitHub zu verbessern und mehr Erfahrung bei der Zusammenarbeit in einem Team zu sammeln. Ich möchte lernen, technische Probleme eigenständiger zu lösen, Verantwortung für meine Aufgaben zu übernehmen und mich aktiv in die Entwicklung unseres gemeinsamen Projekts einzubringen.

---

## Eidesstattliche Erklärung

Alina Aydogdu, Matrikelnr.: 77209619212

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß den Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß den geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten – einschließlich KI-generierter Inhalte – ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.


# Alina Aydogdu

## Verantwortung für das vertikale Feature

### Eigenes Feature: Angebotsübersicht

Verantwortlich für die Angebotsübersicht von HWR Share. Dieses Feature ermöglicht Nutzern, verfügbare Lernmaterialien und Angebote anzusehen und passende Materialien mithilfe von Kategorien sowie Such- und Filterfunktionen zu finden.

Die Umsetzung umfasst das Frontend, die Geschäftslogik und die Datenbankanbindung.

## Verantwortung für das Portfolio

### Portfolio A – Discovery-Prozess und API

Verantwortlich für die Koordination des Discovery-Prozesses und die Abstimmung der API.

Zu den Aufgabenbereichen gehören:

- Planung und Dokumentation der Discovery-Aktivitäten
- Auswertung der Nutzerforschung und Identifikation von Wissenslücken
- Definition des API-Zwecks
- Abstimmung und Überprüfung der API-Funktionalität

---

## Design Decisions that I led

- [05: Gestaltung der Sortierfunktion](../design-decisions/dd-05.md)
- [06: Zugriff auf die Angebotsübersicht für angemeldete Nutzer](../design-decisions/dd-06.md)

---

## AI Directory


| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |Stitch (Google Labs),https://stitch.google.com|KI-gestützte Erstellung und Gestaltung von Benutzeroberflächen für die Webanwendung HWR Share. Unterstützung bei der Entwicklung von Designideen und visuellen Layouts.|UI-Design der Website, insbesondere die Gestaltung der Benutzeroberfläche. Generierte visuelle Elemente und Bilder wurden teilweise in die Website übernommen.|Die gewünschten Benutzeroberflächen wurden mithilfe von einer Texteingabe generiert. Die Ergebnisse dienten als visuelle Grundlage für die Umsetzung der Website.|
| 02 |ChatGPT, https://chatgpt.com/ | KI-gestützte Unterstützung bei der Auswertung und Interpretation der Umfrageergebnisse für HWR Share. | Auswertung der Umfrageergebnisse und Ableitung relevanter Erkenntnisse für die weitere Projektentwicklung. | Die Umfrageergebnisse wurden gemeinsam mit Leonita mithilfe von ChatGPT analysiert und interpretiert. Die gewonnenen Erkenntnisse dienten als Grundlage für die weitere Planung und Gestaltung der Website.|
| 03 |ChatGPT, https://chatgpt.com/ | KI-gestützte Unterstützung bei der Formulierung der Impressums- und Datenschutzerklärung für HWR Share.|Dokumentation: [impressum.html] (https://github.com/leonita7/webapp/blob/main/templates/impressum.html) und [datenschutz.html] (https://github.com/leonita7/webapp/blob/main/templates/datenschutz.html)| Die Inhalte wurden mithilfe von ChatGPT formuliert und an die Funktionen und den Projektkontext von HWR Share angepasst. Die Vorschläge wurden anschließend überprüft und in die Website übernommen.|
| ... |         |                |                                 |                             |
