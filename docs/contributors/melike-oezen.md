# Melike Özen

## Meta-Goals

### Target grade

Mein Ziel ist es, in diesem Modul eine Note zwischen 1,0 und 1,7 zu erreichen. Dafür möchte ich mich aktiv in das Projekt einbringen, meine Aufgaben sorgfältig bearbeiten und die technischen Inhalte nicht nur umsetzen, sondern auch wirklich verstehen. 

### Personal goals

- Ich möchte im Laufe des Projekts sicherer im Umgang mit Python und Flask werden, da ich bisher noch nicht so viel praktische Erfahrung damit gesammelt habe.
- Ich möchte besser verstehen, wie eine Webanwendung aufgebaut ist und wie Frontend, Backend und Datenbank zusammenarbeiten.
- Besonders möchte ich meine Kenntnisse im Bereich Datenbanken und Datenmodelle erweitern und lernen, diese selbstständig umzusetzen.
- Wenn technische Probleme auftreten, möchte ich lernen, diese eigenständiger zu lösen, anstatt direkt auf Hilfe angewiesen zu sein.
- Außerdem ist es mir wichtig, meine Aufgaben zuverlässig zu erledigen, mich mit meinen Teammitgliedern abzustimmen und gemeinsam ein gutes Projektergebnis zu erreichen.

---

## Eidesstattliche Erklärung

Melike Özen, Matrikelnr.: 77203274698

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß den geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten – einschließlich KI-generierte Inhalte – ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

## Vertical Feature Ownership

### Vertical Feature 1 – Nutzer- und Profilverwaltung

Ich bin für die Nutzer- und Profilverwaltung innerhalb von HWR Share verantwortlich. Studierende können ein Konto erstellen, sich anmelden und ihre persönlichen Daten verwalten.

Zu meinem Aufgabenbereich gehören:

- Registrierung neuer Benutzerkonten
- Prüfung auf bereits registrierte E-Mail-Adressen
- Hashing von Passwörtern vor der Speicherung
- Implementierung der Anmeldung und Abmeldung mit Flask-Login
- Erstellung und Schutz der Profilansicht
- Bearbeitung von Vorname und Nachname
- Änderung des Passworts mit Prüfung des bisherigen Passworts
- Anzeige der eigenen Angebote im Profil
- Integration der Statusaktionen im Profilmenü
- Anzeige persönlicher Kennzahlen
- Anbindung der Profilfunktionen an die Datenbank

Die Umsetzung umfasst das Frontend, die Geschäftslogik und die Datenbankanbindung. Bei der Einbindung der Angebotsfunktionen und Statusverwaltung habe ich mit Leonita zusammengearbeitet.

#### Step-by-step Walkthrough

**1. Registrierung**

1. Die Anwendung mit `flask run` starten.
2. Im Browser `http://127.0.0.1:5000/register` öffnen.
3. Vorname, Nachname, E-Mail-Adresse und Passwort eingeben.
4. Das Passwort bestätigen.
5. Die Registrierung abschicken.
6. Erneut versuchen, ein Konto mit derselben E-Mail-Adresse anzulegen.
7. Prüfen, ob eine Fehlermeldung angezeigt wird.

**2. Anmeldung**

1. Die Seite `http://127.0.0.1:5000/login` öffnen.
2. Die registrierte E-Mail-Adresse und das Passwort eingeben.
3. Auf „Anmelden“ klicken.
4. „Mein Profil“ öffnen.
5. Prüfen, ob die persönlichen Daten angezeigt werden.

**3. Profil bearbeiten**

1. „Mein Profil“ öffnen.
2. Auf „Profil bearbeiten“ klicken.
3. Den Vornamen oder Nachnamen ändern.
4. Die Änderungen speichern.
5. Prüfen, ob die geänderten Daten im Profil angezeigt werden.

**4. Passwort ändern**

1. „Profil bearbeiten“ öffnen.
2. Auf „Passwort ändern“ klicken.
3. Das bisherige Passwort eingeben.
4. Das neue Passwort eingeben und bestätigen.
5. Das Formular abschicken.
6. Sich abmelden und mit dem neuen Passwort anmelden.

**5. Eigene Angebote im Profil**

1. „Mein Profil“ öffnen.
2. Zum Bereich „Meine Angebote“ wechseln.
3. Das Aktionsmenü eines eigenen Angebots öffnen.
4. Die Option „Bearbeiten“ auswählen.
5. Bei einem verfügbaren Angebot die Aktion „Als reserviert markieren“ auswählen.
6. Prüfen, ob der aktualisierte Status angezeigt wird.
7. Bei Bedarf die Aktion „Als abgeschlossen markieren“ auswählen.

**6. Kennzahlen ansehen**

1. „Mein Profil“ öffnen.
2. Die Kennzahl „Aktive Angebote“ ansehen.
3. Die Kennzahl „Erfolgreiche Übergaben“ ansehen.
4. Die Kennzahl „Gespeicherte Artikel“ ansehen.

Die Werte werden für das angemeldete Benutzerkonto ermittelt.

**7. Abmeldung**

1. Im Profil auf „Abmelden“ klicken.
2. Anschließend `http://127.0.0.1:5000/profile` öffnen.
3. Prüfen, ob eine erneute Anmeldung erforderlich ist.

#### Proof of Ownership

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Vorbereitung der Anmeldung und Integration von Flask-Login in das Nutzermodell | [52f1a83](https://github.com/leonita7/webapp/commit/52f1a83a2637aa4bf4639c8704fcbb83d59bb512) | [Flask-Login](https://flask-login.readthedocs.io/en/latest/) |
| Implementierung von Registrierung, Login, Logout und erster Profilseite | [c63a424](https://github.com/leonita7/webapp/commit/c63a424b91f116b296b81b52dfbf68bffc59d8e9) | [HWR – Flask](https://hwrberlin.github.io/fswd/flask.html), [Werkzeug Security](https://werkzeug.palletsprojects.com/en/stable/utils/) |
| Erstellung der Profilübersicht und Profilbearbeitung | [3f82d3b](https://github.com/leonita7/webapp/commit/3f82d3b0c77c7c2bc9261e6515a7ad16de2dccdb) | [HWR – User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Implementierung der Passwortänderung mit Prüfung des bisherigen Passworts | [03b0697](https://github.com/leonita7/webapp/commit/03b06979595111bfe793206b71a3f280206a1792) | [Werkzeug Security](https://werkzeug.palletsprojects.com/en/stable/utils/), [HWR – User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Ergänzung der persönlichen Kennzahlen im Profil | [c92d4b4](https://github.com/leonita7/webapp/commit/c92d4b4f5d4594e1a519aa0cbf731b737aee98b8) | [HWR – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Anpassung der Statusabfragen an das Datenmodell | [85dc5c6](https://github.com/leonita7/webapp/commit/85dc5c601c54f6b0c9036e86ebd0a3282d209b26), [20b7eee](https://github.com/leonita7/webapp/commit/20b7eeeb2a58d241ff5f1640115522da64fdd93b) | [HWR – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Anzeige des Angebotsstatus im Profil | [1dcc3aa](https://github.com/leonita7/webapp/commit/1dcc3aa27d769450d48e659a57221cd9e8fc5924) | [HWR – User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Darstellung von Angebotsart und Status auf Deutsch | [0f30a05](https://github.com/leonita7/webapp/commit/0f30a055421970a9a0c712a8f29d2881b0a4d32f) | [HWR – User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Integration der Statusaktionen im Profilmenü | [3a05e90](https://github.com/leonita7/webapp/commit/3a05e9057e1dda7527d214579d7916835177d1ab) | [Flask-WTF](https://flask-wtf.readthedocs.io/en/latest/) |
| Verschieben der Abmeldung ins Profil und Ausrichten der Schaltflächen | [fa71f12](https://github.com/leonita7/webapp/commit/fa71f12859559f7a2eea6f033ef4f90576914fb1) | [HWR – User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Entfernen der Abmeldung aus der Navigation | [2cbad73](https://github.com/leonita7/webapp/commit/2cbad73c1283a1e9eaf0ed1fd88b698e18549bdd) | [HWR – User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Anpassung der Button-Farbe in der gemeinsamen Navigation | [478a100](https://github.com/leonita7/webapp/commit/478a100b84c5913959a3a265f8a6dfad27a3cb60) | [HWR – User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Dokumentation des Vertical Features | [edb126e](https://github.com/leonita7/webapp/commit/edb126e4b53b3b71f19d0c89eecaf32c4c440594) | Contributors-Vorlage |

## Portfolio Ownership

### Portfolio C – User Experience

Ich bin in unserem Team für die Abstimmung einer einheitlichen Nutzererfahrung sowie für die gestalterische und technische Konsistenz von HWR Share verantwortlich.

Zu meinen Aufgabenbereichen gehören:

- Abstimmung der zentralen Nutzerreise
- Vereinheitlichung der Navigation und Seitenstruktur
- Verwendung einheitlicher deutscher Begriffe
- Abstimmung von Formularen, Validierungen und Rückmeldungen
- Vereinheitlichung der Gestaltung von Schaltflächen und Seiten
- Abstimmung der Nutzerführung mit den anderen Teammitgliedern
- Unterstützung gemeinsamer Code-Konventionen und der Integration

| Portfolio Task | Proof |
| :-- | :-- |
| **Navigation und Nutzerführung** | |
| Abmeldefunktion aus der Navigation entfernen | [2cbad73](https://github.com/leonita7/webapp/commit/2cbad73c1283a1e9eaf0ed1fd88b698e18549bdd) |
| Abmeldung im Profil platzieren | [fa71f12](https://github.com/leonita7/webapp/commit/fa71f12859559f7a2eea6f033ef4f90576914fb1) |
| Angebotsstatus und Angebotsart auf Deutsch darstellen | [0f30a05](https://github.com/leonita7/webapp/commit/0f30a055421970a9a0c712a8f29d2881b0a4d32f) |
| Statusaktionen im Profilmenü integrieren | [3a05e90](https://github.com/leonita7/webapp/commit/3a05e9057e1dda7527d214579d7916835177d1ab) |
| **Formulare und Rückmeldungen** | |
| Profilbearbeitung mit Formularvalidierung ergänzen | [3f82d3b](https://github.com/leonita7/webapp/commit/3f82d3b0c77c7c2bc9261e6515a7ad16de2dccdb) |
| Passwortänderung mit Prüfung des aktuellen Passworts ergänzen | [03b0697](https://github.com/leonita7/webapp/commit/03b06979595111bfe793206b71a3f280206a1792) |
| **Gestaltung und Konsistenz** | |
| Schaltflächen in der gemeinsamen Navigation gestalterisch anpassen | [478a100](https://github.com/leonita7/webapp/commit/478a100b84c5913959a3a265f8a6dfad27a3cb60) |
| Persönliche Kennzahlen übersichtlich als Karten darstellen | [c92d4b4](https://github.com/leonita7/webapp/commit/c92d4b4f5d4594e1a519aa0cbf731b737aee98b8) |
| Angebotsstatus an das gemeinsame Datenmodell anpassen | [20b7eee](https://github.com/leonita7/webapp/commit/20b7eeeb2a58d241ff5f1640115522da64fdd93b) |
| **Design Decisions** | |
| Entscheidung zur Passwortänderung mit Prüfung des aktuellen Passworts dokumentieren | [DD-07](../design-decisions/dd-07.md), [03b0697](https://github.com/leonita7/webapp/commit/03b06979595111bfe793206b71a3f280206a1792) |
| Entscheidung zur Platzierung der Abmeldefunktion dokumentieren | [DD-08](../design-decisions/dd-08.md) |
| Entscheidung zur Darstellung der Profilkennzahlen dokumentieren | [DD-09](../design-decisions/dd-09.md) |

---

## Design Decisions that I led

- [07: Passwortänderung mit Prüfung des aktuellen Passworts](../design-decisions/dd-07.md)
- [08: Platzierung der Abmeldefunktion](../design-decisions/dd-08.md)
- [09: Kennzahlen in der Profilübersicht](../design-decisions/dd-09.md)

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT (geplant) | Verständnis der Zusammenarbeit zwischen Profil und Angebotsverwaltung | `app.py`, `templates/profile.html` (Bezug: [3a05e90](https://github.com/leonita7/webapp/commit/3a05e9057e1dda7527d214579d7916835177d1ab)) | Fragevorschlag: Wie können wir die Profilfunktionen mit der Angebotsverwaltung von Leonita abstimmen? Woran könnte es liegen, wenn eigene Angebote zunächst nicht im Profil erscheinen? |
| 02 | ChatGPT (geplant) | Einschätzung der Übersichtlichkeit der Profilseite | `templates/profile.html` (Bezug: [3f82d3b](https://github.com/leonita7/webapp/commit/3f82d3b0c77c7c2bc9261e6515a7ad16de2dccdb)) | Fragevorschlag: Wie sollte ich die persönlichen Daten, eigenen Angebote und Kennzahlen auf der Profilseite anordnen, damit Studierende schnell finden, was sie suchen? |
| 03 | ChatGPT (geplant) | Verständnis der Zuordnung von Profilkennzahlen | `app.py`, `templates/profile.html` (Bezug: [c92d4b4](https://github.com/leonita7/webapp/commit/c92d4b4f5d4594e1a519aa0cbf731b737aee98b8)) | Fragevorschlag: Welche Fehler können auftreten, wenn aktive Angebote, erfolgreiche Übergaben und gespeicherte Artikel für einzelne Nutzer gezählt werden? Wie kann ich die angezeigten Werte überprüfen? |
| 04 | ChatGPT (geplant) | Vergleich der Platzierung der Abmeldefunktion | `templates/base.html`, `templates/profile.html`, [DD-08](../design-decisions/dd-08.md) (Bezug: [fa71f12](https://github.com/leonita7/webapp/commit/fa71f12859559f7a2eea6f033ef4f90576914fb1)) | Fragevorschlag: Welche Vor- und Nachteile hat es, die Abmeldung im Profil statt in der Navigation anzubieten? Welche Variante ist für unsere Plattform verständlicher? |
| 05 | ChatGPT (geplant) | Verständnis des Zusammenspiels der Nutzer- und Profilfunktionen | `app.py`, `forms.py`, `templates/edit_profile.html`, `templates/change_password.html` (Bezug: [03b0697](https://github.com/leonita7/webapp/commit/03b06979595111bfe793206b71a3f280206a1792)) | Fragevorschlag: Wie kann ich überprüfen, ob Anmeldung, Profilbearbeitung und Passwortänderung sinnvoll zusammenarbeiten? Bitte erkläre es ohne fertigen Code. |