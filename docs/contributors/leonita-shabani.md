# Leonita Shabani

## Meta-Goals

### Target grade

1,0 – 1,7

### Personal goals

Ich möchte meine bisherigen Kenntnisse in Python und Flask weiter vertiefen und mehr praktische Erfahrungen bei der Entwicklung einer Webanwendung sammeln. Dabei ist es mir wichtig, die Zusammenhänge zwischen den einzelnen Funktionen besser zu verstehen und das Gelernte selbstständig anzuwenden.

Außerdem möchte ich mich intensiver mit der Gestaltung und Umsetzung von Benutzeroberflächen beschäftigen und lernen, wie man eine Anwendung übersichtlich und benutzerfreundlich aufbaut.

Ein weiteres Ziel ist es, sicherer im Umgang mit Git und GitHub zu werden und die Zusammenarbeit an einem gemeinsamen Projekt besser kennenzulernen. Ich möchte im Laufe des Moduls zunehmend eigenständig arbeiten und meine technischen Fähigkeiten weiterentwickeln.

---

## Eidesstattliche Erklärung

[Leonita Shabani, Matrikelnr.: 77207450382]

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.


---

## Vertical Feature Ownership


### Vertical Feature 1 – Angebotsverwaltung

Ich bin für die Verwaltung der Angebote innerhalb von HWR Share verantwortlich. Angemeldete Studierende können eigene Angebote für ihre Lernmaterialien erstellen, bearbeiten und löschen.

Zu meinem Aufgabenbereich gehören:

- Erstellung des Formulars für neue Angebote
- Validierung der eingegebenen Informationen
- Hochladen und Speichern von Bildern
- Speicherung der Angebote in der Datenbank
- Bearbeitung eigener Angebote
- Löschung eigener Angebote mit vorheriger Bestätigung
- Implementierung der serverseitigen Statusverwaltung
- Überprüfung der Benutzerberechtigungen

Die Umsetzung umfasst das Frontend, die Geschäftslogik und die Datenbankanbindung. Bei der Integration der Statusverwaltung in das Benutzerprofil habe ich mit Melike zusammengearbeitet.

#### Step-by-step Walkthrough

1. Mit einem Benutzerkonto anmelden
2. Die Seite zur Angebotserstellung öffnen
3. Versuchen, ein Angebot ohne Titel zu erstellen
4. Prüfen, ob eine Fehlermeldung angezeigt wird
5. Titel, Beschreibung, Kategorie, Zustand und Campus angeben
6. Zwischen Tauschen und Verschenken wählen
7. Beim Tauschen angeben, was man dafür haben möchte
8. Optional ein Bild hinzufügen
9. Das Angebot erstellen
10. Das erstellte Angebot in der Angebotsübersicht ansehen
11. Das eigene Angebot im Profil bearbeiten
12. Die Änderungen speichern
13. Das Angebot als reserviert markieren
14. Das Angebot wieder als verfügbar markieren
15. Das Angebot als abgeschlossen markieren
16. Prüfen, ob das Angebot nicht mehr in der Angebotsübersicht angezeigt wird
17. Im Profil die Löschfunktion auswählen
18. Die Löschung zunächst abbrechen
19. Die Löschfunktion erneut auswählen und die Löschung bestätigen
20. Prüfen, ob das Angebot nicht mehr im Profil angezeigt wird

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Erstellung des Angebotsformulars und des zugehörigen Templates | [2ef1fdf](https://github.com/leonita7/webapp/commit/2ef1fdfd22750c253326cee1540284ac475cbe16), [af13480](https://github.com/leonita7/webapp/commit/af13480111795601ae763640e2d2500dae03eaeb) | [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Integration der Kategorien und Formularvalidierung | [382d183](https://github.com/leonita7/webapp/commit/382d183c4ad2b428401fa603b23f2cd489942595) | [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html), [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Speicherung der Angebote in der Datenbank | [ce15a69](https://github.com/leonita7/webapp/commit/ce15a6903c910812ad122204d3c74f545fba92d4) | [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implementierung des Bilduploads und Validierung der Dateiformate | [857a851](https://github.com/leonita7/webapp/commit/857a8512856002311f60ec8ae85486ebd49bd730), [09b7123](https://github.com/leonita7/webapp/commit/09b7123d8ffaf3d8a5eb52dae7ca3c6aaa934b06) | [Flask-WTF – Creating Forms](https://flask-wtf.readthedocs.io/en/0.15.x/form/),[Flask – Uploading Files](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/) |
| Ergänzung von Zustand und Campus | [e05a515](https://github.com/leonita7/webapp/commit/e05a5152e7fb37d40fc79647daa026c5de3b92b8) | [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html), [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implementierung der Bearbeitung eigener Angebote | [7ae70be](https://github.com/leonita7/webapp/commit/7ae70be74be41040e4ff6a2b1065e7a0f76ea2d6) | [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html), [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implementierung des Soft Delete | [531fbd5](https://github.com/leonita7/webapp/commit/531fbd5560be9f6b4b59f185c2128e816cb3a671) | [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Erstellung einer Bestätigungsseite vor dem Löschen | [109f7dc](hhttps://github.com/leonita7/webapp/commit)/109f7dc2958e37fd111b336b2b953106b95a2168) | [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Einführung einer separaten Statustabelle | [615fb80](https://github.com/leonita7/webapp/commit/615fb803e5772d163cae19b8e77960967c2286cd) | [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implementierung der serverseitigen Statusverwaltung | [3b74ebb](https://github.com/leonita7/webapp/commit/3b74ebb941b8031236335fbed38a5f7310bcf6dc) | [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-Login Documentation](https://flask-login.readthedocs.io/en/latest/) |



### Vertical Feature 2 – Merkliste

Ich bin außerdem für die Merkliste innerhalb von HWR Share verantwortlich. Angemeldete Studierende können interessante Angebote speichern und zu einem späteren Zeitpunkt wieder aufrufen.

Zu meinem Aufgabenbereich gehören:

- Speichern fremder Angebote in der Merkliste
- Anzeige der gespeicherten Angebote
- Entfernen einzelner Angebote aus der Merkliste
- Leeren der gesamten Merkliste
- Berücksichtigung des aktuellen Angebotsstatus
- Speicherung der Merkliste in der Datenbank
- Gestaltung der Merkliste und Anbindung an die Angebotsübersicht

#### Regeln der Merkliste

- Eigene Angebote können nicht zur Merkliste hinzugefügt werden
- Reservierte Angebote können nicht neu gespeichert werden
- Bereits gespeicherte Angebote bleiben bei einer Reservierung sichtbar
- Abgeschlossene und gelöschte Angebote werden nicht mehr angezeigt

#### Step-by-step Walkthrough

1. Mit einem Benutzerkonto anmelden
2. Die Angebotsübersicht öffnen
3. Ein verfügbares Angebot einer anderen Person auswählen
4. Das Angebot zur Merkliste hinzufügen
5. Die Merkliste öffnen
6. Prüfen, ob das gespeicherte Angebot angezeigt wird
7. Über die Merkliste die Detailseite des Angebots öffnen
8. Zur Merkliste zurückkehren
9. Das gespeicherte Angebot aus der Merkliste entfernen
10. Mehrere Angebote zur Merkliste hinzufügen
11. Die gesamte Merkliste leeren
12. Prüfen, ob die Merkliste leer ist

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Implementierung der Merkliste mit Hinzufügen, Entfernen und Leeren gespeicherter Angebote | [c547c67](https://github.com/leonita7/webapp/commit/c547c6756d86f1625dd24c8a297f7beb9812b311) | [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html), [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Gestaltung der Merklistenübersicht | [aea3610](https://github.com/leonita7/webapp/commit/aea36107cda434ab0d295c3ac499275e5801369d) | [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Ergänzung der Anzeige von Campus und Zustand | [eba6f5d](https://github.com/leonita7/webapp/commit/eba6f5dc4c0bbd2194f16eb6d3d030556fdf45af) | [Jinja Documentation](https://jinja.palletsprojects.com/en/stable/templates/) |
| Integration der Angebotsdetailseite in die Merkliste | [c897a73](https://github.com/leonita7/webapp/commit/c897a731338d4d35f99fdc742f7e31cced9ce516) | [Flask Documentation](https://flask.palletsprojects.com/en/stable/) |
| Anpassung der Merklistenfunktionalität unter Berücksichtigung des Angebotsstatus und des Eigentümers | [4a033d4](https://github.com/leonita7/webapp/commit/4a033d4669e7382ccdf2a3a8f295e40f63d7fba8) | [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-Login Documentation](https://flask-login.readthedocs.io/en/latest/) |
---

## Portfolio Ownership

### Portfolio B – App Scope

Ich bin in unserem Team für die Abstimmung des Funktionsumfangs der Anwendung und die Koordination der Datenintegration verantwortlich.

Zu meinen Aufgabenbereichen gehören:

- Übertragung der Discovery-Ergebnisse in den App-Umfang
- Pflege des Wertversprechens
- Priorisierung der Funktionen
- Koordination des Datenmodells und der Datenbankstruktur
- Abstimmung von Beziehungen, Schlüsseln und Datenbankbedingungen

| Portfolio Task | Proof |
| :-- | :-- |
| **App Scope** | |
| Übertragung der Discovery-Ergebnisse in den Funktionsumfang | [Solution Elements](../product-discovery/03-solution-elements.md) |
| Pflege und Weiterentwicklung des Wertversprechens | [Value Proposition](../01-value-proposition.md) |
| Aktualisierung der Happy Paths und des Funktionsumfangs | [4bbc188](https://github.com/leonita7/webapp/commit/4bbc18834582125804b1abd122abcd769c377c2a) |
| Priorisierung und Ergänzung der Funktionen | [45f366c](https://github.com/leonita7/webapp/commit/45f366cb87a11e4765cffbb1df0c1e0d1d6a7620) |
| **Datenintegration** | |
| Erstellung der Datenbankstruktur | [b797cea](https://github.com/leonita7/webapp/commit/b797cea2d35aab8e3d9788f7cf63483b36f104a6) |
| Dokumentation des Datenmodells | [Data Model](../02-data-model.md), [d711de4](https://github.com/leonita7/webapp/commit/d711de427a2ab784dd1979831ae9c733097ef22c) |
| Erstellung des ER-Diagramms | [ecf8144](https://github.com/leonita7/webapp/commit/ecf8144f7a162155d66b5f9f753a8aba0f089558) |
| Dokumentation der Entitäten und Beziehungen | [b99c585](https://github.com/leonita7/webapp/commit/b99c5852a97170d78a17b6eb77258c25e9bd828f) |
| Überarbeitung der Datenbankstruktur | [615fb80](https://github.com/leonita7/webapp/commit/615fb803e5772d163cae19b8e77960967c2286cd) |
| Erstellung von Beispielangeboten und Merklisteneinträgen | [28e834d](https://github.com/leonita7/webapp/commit/28e834d2843978bfaacf388fa3ecec72945c597d) |

---

## Design Decisions that I led

- [01: Separate status table or status attribute](../design-decisions/dd-01.md)
- [02: Direct deletion vs. deletion with confirmation](../design-decisions/dd-02.md)


## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT | Unterstützung bei der Auswertung unserer Umfrage. | Product Discovery | Gemeinsam mit Alina Aydogdu habe ich ChatGPT genutzt, um die Ergebnisse unserer Umfrage auszuwerten und besser zu verstehen, welche Funktionen für die Studierenden besonders wichtig sind. |
| 02 | ChatGPT | Verständnisfrage zur lokalen Datenbank und zur Zusammenarbeit in der Gruppe. | [db.py](../../db.py) | Iich wollte verstehen, warum meine Gruppenmitglieder die Angebote nicht sehen können, die in meiner lokalen Datenbank erstellt habe. Prompt: „ kurze frage für ein hochschulprojekt machen wir gemeinsam eine webanwendung mit flask und nutzen sqlite als datenbank. wir arbeiten alle über github an dem gleichen projekt. warum sehen meine gruppenmitglieder die angebote nicht die ich in meiner lokalen datenbank erstellt habe? obwohl wir alle mit dem gleichen repository arbeiten?“ |
| 03 | ChatGPT | Verständnisfrage zu einer separaten Tabelle für den Angebotsstatus. | [db.py](../../db.py), [dd-01.md](../design-decisions/dd-01.md) | ich habe mir die Vor- und Nachteile einer separaten Statustabelle erklären lassen. Prompt:  "wir entwickeln für ein hochschulprojekt eine webanwendung mit flask und sqlalchemy wo studierende lernmaterialien tauschen oder verschenken können. unsere angebote können den status verfügbar, reserviert, abgeschlossen oder gelöscht haben. was sind die vor und nachteile wenn wir für den status eine separate tabelle machen statt den status direkt als attribut in der listing tabelle zu haben?" |