# CLAUDE.md – Arbeitsregeln für dieses Repository

## Kommunikation
- Mit Saeid (dem Nutzer) **auf Persisch (Farsi)** sprechen.
- Inhalte des Repositorys sind auf **Deutsch** (Wurzelverzeichnis) und **Englisch** (`en/`).

## Rollen
- Saeid ist der **einzige Maintainer** dieses Repositorys. Andere schicken ihm Änderungswünsche, er (bzw. Claude) pflegt sie ein.

## Struktur
- DE-Inhalte im Wurzelverzeichnis: `01-strategie/`, `02-recherche/`, `03-episoden/` (E01–E06), `04-vorlagen/`, `README.md`, `CHANGELOG.md`.
- EN-Spiegel unter `en/` (`01-strategy/`, `02-research/`, `03-episodes/`, `04-templates/`, `README.md`, `CHANGELOG.md`).
- Website: `docs/index.html` (wird von GitHub Pages veröffentlicht: https://ebrahimimediapro.github.io/iph-videoreihe-2027/). Nie von Hand bearbeiten – wird erzeugt.
- Build: `tools/build_site.py` (Seitenliste + Rendering), `tools/template.html` (Layout/Design).

## Regeln für jede Änderung
1. **Jede inhaltliche Änderung gleichzeitig in DE und EN** vornehmen.
2. Danach `python tools/build_site.py` ausführen.
3. Je eine Zeile in `CHANGELOG.md` (DE) und `en/CHANGELOG.md` (EN) ergänzen (Format: `## JJJJ-MM-TT – Titel` + Stichpunkte, neueste oben).
4. Mit einer **kurzen, klaren Commit-Nachricht auf Deutsch** committen und pushen.

## Neue Seite
- `.md`-Datei in **beiden Sprachen** anlegen.
- In `tools/build_site.py` in der Seitenliste per `add(id, gruppe, de_titel, en_titel, de_pfad, en_pfad)` eintragen.
- Build ausführen, prüfen, CHANGELOG ergänzen, committen, pushen.

## Design
- `tools/template.html` bleibt **minimal und aufgeräumt, Menü links**.
- Design nur ändern, wenn Saeid es ausdrücklich verlangt.

## Vorsicht
- **Vor dem Löschen einer Datei oder jeder größeren strukturellen Änderung Saeid fragen.**
- Keine Videodateien ins Repository (nur Links auf IPH-Server/SharePoint).

## Technische Hinweise (Windows-Rechner von Saeid)
- Python: `C:\Users\ebrahimi\AppData\Local\Programs\Python\Python312\python.exe`, Paket `markdown` installiert.
- Falls `git`/`python` in einer Shell nicht gefunden werden: PATH neu laden mit
  `$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')`.
