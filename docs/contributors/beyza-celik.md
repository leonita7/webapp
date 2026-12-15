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

### Vertical Feature - Angebotsdetailansicht und Chat

Ich bin für die Detailansicht einzelner Angebote und die Chatfunktion innerhalb von HWR Share verantwortlich. Studierende können ein Angebot öffnen, die zugehörigen Angebots- und Anbieterinformationen ansehen und mit der anbietenden Person Kontakt aufnehmen.
Zu meinem Aufgabenbereich gehören:

- Umsetzung der Detailansicht für einzelne Angebote
- Anzeige der vorhandenen Angebots- und Anbieterinformationen
- Darstellung des Angebotsbildes beziehungsweise eines Hinweises bei fehlendem Bild
- Verknüpfung der Angebotsübersicht mit der Detailansicht
- Kontaktaufnahme mit der anbietenden Person über das Angebot
- Verhinderung einer Kontaktaufnahme mit dem eigenen Konto
- Anzeige der eigenen Unterhaltungen über „Nachrichten“
- Anzeige der Gesprächspartner und Nachrichtenverläufe
- Senden und Speichern von Textnachrichten
- Verhinderung leerer Nachrichten
- Beschränkung des Chat-Zugriffs auf die beteiligten Benutzerkonten
- Anzeige neuer Nachrichten beim erneuten Laden der Seite
- Erhaltung der Nachrichten nach Abmeldung und erneuter Anmeldung
- Erhaltung bestehender Chatverläufe bei gelöschten Angeboten
- Sperrung des Nachrichtenversands bei gelöschten Angeboten
- Ausblenden des Nachrichtenformulars bei gelöschten Angeboten
- Anpassung der Chatfunktion an das gemeinsame Statusmodell
- Anbindung der Angebotsdetailansicht und Chatfunktion an die vorhandene Datenbank

Die Umsetzung umfasst das Frontend, die Geschäftslogik und die Datenbankanbindung meines Features. Die von Leonitas Angebotsverwaltung bereitgestellten Daten werden in meiner Detailansicht angezeigt.

### Step-by-step Walkthrough

**Voraussetzungen**

Die Anwendung läuft, zwei Benutzerkonten und mindestens ein verfügbares Angebot sind vorhanden. Das Angebot gehört dem ersten Konto. Das zweite Konto wird zur Kontaktaufnahme verwendet. Die Einrichtung von Kategorien und Angeboten gehört zur Vorbereitung und ist nicht Bestandteil meines Features.


#### 1. Angebotsdetails und Anbieterinformationen ansehen

1. Mit dem zweiten Benutzerkonto [anmelden](http://127.0.0.1:5056/login).
2. Die [Angebotsübersicht](http://127.0.0.1:5056/listings/) öffnen.
3. Ein verfügbares Angebot des ersten Kontos auswälen.
4. Prüfen, ob die Angebotsdetaills und Anbieterinformationen angezeigt werden.
5. Die Bildanzeige prüfen. Falls kein Bild hinterlegt ist, wird der entsprechende Hinweis angezeigt. 

#### 2. Nachricht senden

1. In der Angebotsdetailansicht die Schaltfläche zum Nachrichtensenden auswählen.
2. Eine Testnachricht eingeben und absenden. 
3. Prüfen, ob sie im Nachrichtenverlauf erscheint.

#### 3. Nachricht empfangen und beantworten 

1. Abmelden und mit dem ersten Konto anmelden. 
2. In der Navigation "Nachrichten" öffnen. 
3. Die Unterhaltung mit dem zweiten Konto auswählen.
4. Die Nachricht lesen und eine Antwort senden.

#### 4. Neue Nachrichten durch Neuladen anzeigen

1. Den Chat mit dem zweiten Konto in einem getrennten Browserprofil öffnen.
2. Mit dem ersten Konto eine weitere Nachricht senden.
3. Die Chatseite beim zweiten Konto neu laden.
4. Prüfen, ob die neue Nachricht angezeigt wird.

#### 5. Leere Nachrichten verhindern

1. Im Chat das Nachrichtenfeld leer lassen und auf „Senden“ klicken.
2. Den Versuch mit ausschließlich Leerzeichen wiederholen.
3. Prüfen, ob keine dieser Eingaben als neue Nachricht im Verlauf erscheint.

#### 6. Nachrichten nach erneuter Anmeldung erhalten

1. Abmelden und mit demselben Konto erneut anmelden.
2. Über „Nachrichten“ die Unterhaltung öffnen.
3. Prüfen, ob der bisherige Verlauf weiterhin vorhanden ist.

#### 7. Zugriff durch ein unbeteiligtes Konto verhindern

1. Als Gesprächsteilnehmer die Browseradresse des Chats kopieren.
2. Abmelden und mit einem dritten, unbeteiligten Konto anmelden.
3. Die kopierte Adresse öffnen.
4. Prüfen, ob der Zugriff mit HTTP-Status 403 verweigert wird.
5. Prüfen, ob die fremde Unterhaltung nicht in der eigenen Nachrichtenübersicht erscheint.

#### 8. Chat nach dem Löschen des Angebots ansehen

Diesen Schritt zuletzt mit einem dafür vorgesehenen Testangebot durchführen.

1. Mit dem Eigentümerkonto das Testangebot über die vorhandene Angebotsverwaltung löschen.
2. Über „Nachrichten“ die bestehende Unterhaltung öffnen.
3. Prüfen, ob die bisherigen Nachrichten weiterhin lesbar sind.
4. Prüfen, ob das Nachrichtenformular ausgeblendet ist.
5. Die Anzeige mit dem zweiten Konto ebenfalls prüfen.

Das Löschen erfolgt über die Angebotsverwaltung. Gegenstand dieser Prüfung ist das Verhalten meiner Chatfunktion nach dem Löschen.

#### Proof of Ownership

| **Activities** | **Proof, e.g., git commits** | **Sources used** |
| -------------- | ---------------------------- | ---------------- |
| Gestaltung einer ersten Chatoberfläche mit Beispieldate | [9b508fc - Chat-Oberfläche mit Beispieldaten erstellt](https://github.com/leonita7/webapp/commit/9b508fc) | <http(https://hwrberlin.github.io/fswd/sqlalchemy.html)> , <http(https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-xxi-user-notifications)> |
| Integration der Angebotsdetailansicht und Kontaktaufnahme über ein Angebot | [29314a5](https://github.com/leonita7/webapp/commit/29314a5) | <https(https://hwrberlin.github.io/fswd/flask.html)> , <http(https://github.com/afsalat/Chat-Engine/blob/main/templates/chat_list.html)> |
| Verarbeitung von Nachrichten über ein Formular und Weiterleitung nach dem Senden | [29314a5](https://github.com/leonita7/webapp/commit/29314a5) | <https(https://hwrberlin.github.io/fswd/flask.html#62-html-form-http-post-request)> |
| Speicherung und Abfrage von Nachrichten und Konversationen | [29314a5](https://github.com/leonita7/webapp/commit/29314a5) | <http(https://hwrberlin.github.io/fswd/sqlalchemy.html)> |
| Beschränkung des Chat-Zugriffs auf angemeldete Gesprächsteilnehmer | [29314a5](https://github.com/leonita7/webapp/commit/29314a5) | <http(https://flask-login.readthedocs.io/en/latest/#how-it-works)> & <http(https://flask-sqlalchemy.palletsprojects.com/en/stable/queries/#insert-update-delete)> |
| Erhaltung der Chatansicht und Sperrung weiterer Nachrichten bei gelöschten Angeboten | [29314a5](https://github.com/leonita7/webapp/commit/29314a5) & [e57c4f5](https://github.com/leonita7/webapp/commit/e57c4f5) | <http(https://flask.palletsprojects.com/en/stable/quickstart/#redirects-and-errors)> & <http(https://flask-sqlalchemy.palletsprojects.com/en/stable/queries/#insert-update-delete)> |
| Anpassung der Chatprüfung an die seperate Status-Tabelle und Verbindung der Navigation | [e57c4f5](https://github.com/leonita7/webapp/commit/e57c4f5) | <http(https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Vereinheitlichung des Rücklinks in der Angebotsetailansicht zu “Zur Angebotsübersicht" | [14bb9f7](https://github.com/leonita7/webapp/commit/14bb9f7) | Bestehende Begriffe der gemeinsamen Benutzeroberfläche | 



## Portfolio Ownership

### Portfolio D – Produktregeln, Dokumentationsqualität und Repository-Abgabe

Verantwortlich für die Abstimmung gemeinsamer Produktregeln sowie die Qualitätssicherung der Projektdokumentation und die Vorbereitung der Repository-Abgabe.

Zu den Aufgabenbereichen gehören:

- Abstimmung und Dokumentation gemeinsamer Produktregeln
- Überprüfung der einheitlichen Umsetzungen dieser Regeln
- Kontrolle der Vollständigkeit und Verständlichkeit der Projektdokumentation 
- Überprüfung der Designentscheidungen und indivudellen Beitragsnachweise 
- Kontrolle der README und der Installations- und Startanleitung
- Koordination eines vollständigen Abgabestands im Repository 

| **Portfolio Task** | **Proof** |
| ------------------ | --------- |
| **Produktregeln** | |
| Verhalten bestehender Chats nach dem Löschen eines Angebots dokumentieren | [dd-04](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-04.md), Umsetzung in [29314a5](https://github.com/leonita7/webapp/commit/29314a5) und Anpassung in  [e57c4f5](https://github.com/leonita7/webapp/commit/e57c4f5) |
| Entscheidung zur Aktualisierung eingehender Nachrichten durch erneutes Laden dokumentieren | [dd-03](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-03.md) |
| **Dokumentationsqualität** | |
| Eigene Zuständigkeiten und Beiträge dokumentieren und überarbeiten | [1b0fba6](https://github.com/leonita7/webapp/commit/1b0fba6), [89baf41](https://github.com/leonita7/webapp/commit/89baf41) |
| Designentscheidung für das eigene Feature dokumentieren | [dd-03](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-03.md) , [dd-04](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-04.md) |
| **Repository-Abgabe** | |
| Eigenen Feature-Beitrag zur Integration in den gemeinsamen Hauptbranch bereitstellen | [Pull Request #17- Feature/beyza chat](https://github.com/leonita7/webapp/pull/17) |
| README und Startanleitung auf Nachvollziehbarkeit prüfen | [README](https://github.com/leonita7/webapp/blob/main/README.md) |


## Design Decisions that I led

- [03: Aktualisierung des Chatverlauf durch manuelles Neuladen der Seite](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-03.md) 

- [04: Umgang mit Chats bei gelöschten Angeboten](https://github.com/leonita7/webapp/blob/main/docs/design-decisions/dd-04.md) 



## AI Directory


| **#** | **AI Tool** | **Purpose of Use** | **Affected Sections (Code+Docs)** | **Remarks, Procedure, Prompts** |
| ----- | ----------- | ------------------ | --------------------------------- | ------------------------------- |
| 01 | Google KI-Mddus | Nachfrage für das Neuladen der Chatseite, ob es eine automatische Alternative ohne Nutzung von JavaSkript gibt | [Chat und Angebotsdetail integriert, 2931a5](https://github.com/leonita7/webapp/commit/29314a5) | Mein Prompt an Google KI-Modus: "kann man über vs code mit nur flask und JINJA und python ein automatisch aktualisierende chat Funktion entwickeln oder braucht mana java bzw Javaskript dafür? sag nur ob es möglich ist ohne ein code zugeben" |
| 02 | Google KI-Modus | Vergleich mit Ebay und Vinted zur Nachrichtensperre nach dem Löschen eines Angebots | [chat_feature.py](https://github.com/leonita7/webapp/blob/main/chat_feature.py) | "wenn man bei vinted oder ebay ein hochgeladnes artikel löscht, kann man die person dann noch anschreiben auf den artikel was die person online gestellt hat oder ist die chatfunktion für diesen artikel dann weg" |
| 03 | Google KI-Modus | Um den Vorteil für das Erhalten des Chatsverlaufs, zu einem bereits gelöschten Angebot, zu verstehen (Meine Frage an Google KI-Modus war zwar für Ebay und Vinted gerichtet, aber dieselben Vorteile gelten ja auch für unsere Chatfunktion) | [app.py](https://github.com/leonita7/webapp/blob/main/app.py) | "was sind die Vorteile wenn man den chat weiterhin einsehen kann obwohl man den Artikel bereits verkauft oder gelöscht hat?" | 
| 04 | Google KI-Modus | Öffentlich zugängliche Quellen für die Erstellung von CHat-Funktionen |  [Chat und Angebotsdetail integriert, 2931a5](https://github.com/leonita7/webapp/commit/29314a5) | "gibt es quellen von flask git github die über python jinja und flask eine private chat funktion zeigen?“ |

