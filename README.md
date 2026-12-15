# [HWR-Share]

HWR-Share ist eine digitale Tauschplattform für Studierende der Hochschule für Wirtschaft und Recht Berlin (HWR Berlin). Ziel des Projekts ist es, den Austausch von gebrauchten Lernmaterialien wie Fachbüchern, Taschenrechnern und anderen Studienutensilien zu erleichtern und Studierenden eine nachhaltige Alternative zum Neukauf zu bieten.

Nutzerinnen und Nutzer können eigene Artikel einstellen, nach benötigten Materialien suchen und Tauschanfragen an andere Studierende senden. Anbieter können diese Anfragen annehmen oder ablehnen. Nach erfolgreicher Übergabe kann der Tausch als abgeschlossen markiert werden.

Die Plattform richtet sich an zwei Nutzergruppen: Studierende, die Lernmaterialien anbieten möchten, und Studierende, die bestimmte Materialien suchen. Durch die Beschränkung auf die HWR Berlin entsteht eine hochschulinterne Community, die den Austausch unter Studierenden fördert und zur Wiederverwendung von Ressourcen beiträgt.


## Dokumentation
- [Dokumentation](docs/README.md)
- [Contributors](docs/contributors/README.md)
## Voraussetzungen
- Python 3.11 oder neuer (empfohlen)
- Git
- Ein Webbrowser
- Ein Terminal

## Installation

### 1. Projekt herunterladen

```bash
git clone https://github.com/leonita7/webapp.git
cd webapp
```

### 2. Virtuelle Umgebung erstellen

Unter macOS oder Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Unter Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Abhängigkeiten installieren

Nach dem Aktivieren der virtuellen Umgebung werden die benötigten Pakete installiert.

```bash
python -m pip install -r requirements.txt
```

## Datenbank

HWR Share verwendet SQLite und Flask-SQLAlchemy.

Beim Start der Anwendung werden die benötigten Datenbanktabellen und fehlende Angebotsstatus automatisch angelegt. Die Datenbank befindet sich unter `instance/hwr_share.sqlite`.

Für das Erstellen von Angeboten müssen Kategorien vorhanden sein.

## Anwendung starten

Im Projektordner mit aktivierter virtueller Umgebung Flask starten.

```bash
flask --app app run
```

Anschließend im Browser öffnen

http://127.0.0.1:5000

Mit `Ctrl+C` kann der lokale Server beendet werden.
