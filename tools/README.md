# tools – Website bauen

Die Website (`docs/index.html`) wird aus den Markdown-Dateien des Repos erzeugt.

## Einmalig
```
pip install markdown
```

## Nach jeder Änderung an den .md-Dateien
```
python tools/build_site.py
git add -A && git commit -m "Inhalt aktualisiert" && git push
```
GitHub Pages veröffentlicht die neue Version nach ca. 1 Minute unter
https://ebrahimimediapro.github.io/iph-videoreihe-2027/

## Dateien
- `build_site.py` – liest DE-Dateien und `en/`-Spiegel, baut die Seitenliste (Startseite, Strategie, Recherche, Episoden E01–E06, Vorlagen) und schreibt `docs/index.html`.
- `template.html` – Layout und Design (Menü links, minimal, DE/EN-Umschalter).

## Neue Seite hinzufügen
1. Markdown-Datei in DE **und** EN anlegen.
2. In `build_site.py` in der Seitenliste (`add(...)`) eintragen – ID, Gruppe, DE/EN-Titel, DE/EN-Pfad.
3. Skript ausführen, prüfen, pushen.

## Hinweis für Claude Code
Repo-Struktur: DE-Inhalte im Wurzelverzeichnis (`01-strategie` … `04-vorlagen`), EN-Spiegel unter `en/`. Beide Sprachen immer gemeinsam ändern, danach `python tools/build_site.py` ausführen und `CHANGELOG.md` (DE und EN) ergänzen.
