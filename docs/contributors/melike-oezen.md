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

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage. melike2

# Vertical Feature Ownership

## Eigenes Feature: Nutzer und Profile

Ich bin für die nutzerbezogenen Funktionen von HWR Share verantwortlich. Dazu gehören die Registrierung und der Login, die Erstellung und Verwaltung von Nutzerprofilen sowie die Anzeige der eigenen Angebote. Außerdem kümmere ich mich um die zugehörigen Benutzerfunktionen und Berechtigungen.

Die Umsetzung umfasst das Frontend, die Geschäftslogik und die Datenbankanbindung.

### Registrierung

Bei der Registrierung können neue Nutzer ein Konto anlegen. Dabei prüfe ich, ob die angegebene E-Mail-Adresse bereits verwendet wird. Das Passwort wird vor dem Speichern gehasht, damit es nicht im Klartext in der Datenbank steht.

### Login und Logout

Beim Login werden die eingegebenen Zugangsdaten überprüft. Bei erfolgreicher Anmeldung wird eine Sitzung gestartet. Beim Logout wird diese Sitzung beendet.

### Profil und Profilbearbeitung

Das eigene Profil ist nur für angemeldete Nutzer zugänglich. Dort können sie ihren Vornamen, Nachnamen und ihr Passwort ändern.

### Eigene Angebote und Berechtigungen

Unter „Meine Angebote“ können Nutzer ihre Angebote ansehen, bearbeiten, löschen und deren Status ändern. Bei jeder Änderung prüft der Server, ob das Angebot zum angemeldeten Konto gehört. So bleiben fremde Angebote geschützt.

Nutzer können eigene Angebote als verfügbar, reserviert oder abgeschlossen markieren. Die Statusänderung erfolgt über ein Formular mit CSRF-Schutz.

### Kennzahlen

Im Profil werden die Anzahl der aktiven Angebote, der erfolgreichen Übergaben und der gespeicherten Artikel angezeigt. Die Werte werden aus der Datenbank für den angemeldeten Nutzer ermittelt. Dadurch erhalten Nutzer einen schnellen Überblick über ihre Aktivitäten.

### Technische Umsetzung

Die Flask-Anwendung wird in `app.py` gesteuert. Die Datenmodelle liegen in `db.py`, die Formulare in `forms.py`. Die Benutzeroberfläche wird über die HTML-Dateien dargestellt.

Die Profilansicht befindet sich in `templates/profile.html`. Die Anmeldung wird mit Flask-Login verwaltet. Die Datenbankanbindung erfolgt über Flask-SQLAlchemy.

---

# Portfolio Ownership

## Portfolio C – Nutzererfahrung und Design- und Code-Konsistenz

Ich bin im Team für die Abstimmung einer einheitlichen Nutzererfahrung sowie für die gestalterische und technische Konsistenz der Anwendung verantwortlich.

Zu meinen Aufgabenbereichen gehören:

- Abstimmung der zentralen Nutzerreise
- Einheitliche Navigation und Seitenstruktur
- Abstimmung einheitlicher Formulare, Validierungen und Rückmeldungen
- Überwachung gemeinsamer Code-Konventionen und der Integration

