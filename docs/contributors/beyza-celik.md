# Beyza-Nur Celik

## Meta-Goals

### Target grade

Mein Ziel ist es, in diesem Modul eine Bewertung zwischen 1,0 und 1,7 zu erreichen.

### Personal goals

Ich möchte meine bisherigen Kenntnisse und Erfahrungen in das gemeinsame Projekt einbringen. Gleichzeitig möchte ich durch Trainings, selbstständige Übungen und die Zusammenarbeit im Team dazulernen und neue Erkenntnisse direkt in unserem Projekt anwenden.

Ein besonderer Schwerpunkt liegt für mich darauf, meine Kenntnisse in Python und Flask auszubauen. Dafür möchte ich regelmäßig eigenständig Python-Aufgaben bearbeiten und üben, eigene Lösungswege zu entwickeln. So möchte ich beim Programmieren sicherer werden und besser nachvollziehen können, wie und warum mein Code funktioniert.

Außerdem möchte ich mehr praktische Erfahrung bei der Entwicklung einer Webanwendung sammeln. Ich möchte verstehen, wie eine solche Anwendung strukturiert aufgebaut wird und wie Frontend, Backend und Datenbank zusammenarbeiten. Dabei ist mir wichtig, die Zusammenhänge zu verstehen und einzelne Funktionen zunehmend selbstständig umsetzen zu können.

Auch meinen Umgang mit Git und GitHub möchte ich verbessern. Dazu gehört für mich, Änderungen nachvollziehbar zu dokumentieren und gemeinsam mit anderen am Code zu arbeiten.

Im Team möchte ich mich aktiv beteiligen, eigene Ideen einbringen und Verantwortung für meine Aufgaben übernehmen. Bei Schwierigkeiten möchte ich zunächst selbst nach Lösungen suchen und bei Bedarf gezielt Fragen stellen. Mein Ziel ist es, auf diese Weise zum Fortschritt unseres Projekts beizutragen und meine Fähigkeiten weiterzuentwickeln und diese aktiv einzubringen.

---

## Eidesstattliche Erklärung

Beyza-Nur Celik, Matrikelnr.: 77201368150

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß den Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß den geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten – einschließlich KI-generierter Inhalte – ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

Ich war für die Gestaltung und Umsetzung der **Angebotsdetailansicht und Chatfunktion** in unserem Projekt HWR Share verantwortlich. 

Meine Aufgaben umfassten die Darstellung der Angebotsinformation sowie die Möglichkeit, über ein Angebot eine Unterhaltung mit der anbietenden Person zu beginnen. Dazu gehörten die Übersicht eigener Unterhaltungen, die Anzeige des Nachrichtenverlaufs und das senden von Nachrichten. 
Zudem habe ich die Angebotsübersicht mit der Detailseite und den Navigationseintrag "Nachhrichten" mit dem Postfach verbunden. 

Im Backend entwickelte ich die Flask-Routen und Datenbankzugriffe für die vorhandenen Tabellen ´Conversation` und ´Message`.
Die Chatfunktion prüft, ob die angemeldete Person an der jeweiligen Unterhaltung beteiligt ist, und verhindert unbefugtes Lesen und Senden sowie leere Nachrichten. Nachrichten werden dauerhaft gespeichert und nach dem Neuladen angezeigt. 
Bei gelöschten Angeboten bleibt der Verlauf erhalten, während neue Nachrichten gesperrt werden. 

Zusätzlich  passte ich meinen Bereich an die gemeinsame ´ListingsStatus`-Struktur an und testete den gegenseitigen Nachrichtenversand mit zwei Benutzerkonten. 

## Verantwortung für das vertikale Feature

### Eigenes Feature: Angebotsdetails und Chat

Verantwortlich für die Detailansicht der Angebote und die Chatfunktion innerhalb von HWR Share. Nutzer sollen detaillierte Informationen zu Angeboten einsehen und miteinander kommunizieren können. Außerdem soll die Kommunikation zur Vereinbarung von Übergabetreffen ermöglicht werden.

Die Umsetzung umfasst das Frontend, die Geschäftslogik und die Datenbankanbindung.

## Verantwortung für das Portfolio

### Portfolio D – Produktregeln, Dokumentationsqualität und Repository-Abgabe

Verantwortlich für die Abstimmung gemeinsamer Produktregeln sowie die Qualitätssicherung der Projektdokumentation und die Vorbereitung der Repository-Abgabe.

Zu den Aufgabenbereichen gehören:

- Abstimmung und Dokumentation gemeinsamer Produktregeln
- Überprüfung der einheitlichen Umsetzungen dieser Regeln
- Kontrolle der Vollständigkeit und Verständlichkeit der Projektdokumentation 
- Überprüfung der Designentscheidungen und indivudellen Beitragsnachweise 
- Kontrolle der README und der Installations- und Startanleitung
- Koordination eines vollständigen Abgabestands im Repository 


## Design Decisions that I led

- [03: Aktualisierung des Chatverlauf durch manuelles Neuladen der Seite](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-03.md) 

- [04: Umgang mit Chats bei gelöschten Angeboten](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-04.md) 



## AI Directory


| **#** | **AI Tool** | **Purpose of Use** | **Affected Sections (Code+Docs)** | **Remarks, Procedure, Prompts** |
| ----- | ----------- | ------------------ | --------------------------------- | ------------------------------- |
| 01 | Google KI-Mddus | Nachfrage für das Neuladen der Chatseite, ob es eine automatische Alternative ohne Nutzung von JavaSkript gibt | [Chat und Angebotsdetail integriert, 2931a5](https://github.com/leonita7/webapp/commit/29314a5) | Mein Prompt an Google KI-Modus: "kann man über vs code mit nur flask und JINJA und python ein automatisch aktualisierende chat Funktion entwickeln oder braucht mana java bzw Javaskript dafür? sag nur ob es möglich ist ohne ein code zugeben" |
| 02 | Google KI-Modus | Vergleich mit Ebay und Vinted zur Nachrichtensperre nach dem Löschen eines Angebots | [chat_feature.py](https://github.com/leonita7/webapp/blob/main/chat_feature.py) | | "wenn man bei vinted oder ebay ein hochgeladnes artikel löscht, kann man die person dann noch anschreiben auf den artikel was die person online gestellt hat oder ist die chatfunktion für diesen artikel dann weg" |
| 03 | Google KI-Modus | Um den Vorteil für das Erhalten des Chatsverlaufs, zu einem bereits gelöschten Angebot, zu verstehen (Meine Frage an Google KI-Modus war zwar für Ebay und Vinted gerichtet, aber dieselben Vorteile gelten ja auch für unsere Chatfunktion) | [app.py](https://github.com/leonita7/webapp/blob/main/app.py) | "was sind die Vorteile wenn man den chat weiterhin einsehen kann obwohl man den Artikel bereits verkauft oder gelöscht hat?" | 

