# KitchenLog 0.1.0-alpha.3

Nicht freigegebene PWA-Testversion. Nur synthetische Testdaten verwenden. Keine native iOS-App und keine App-Store-Installation.

## Bereitstellung
1. Vor dem Update vorhandene Daten über Einstellungen > Private Datensicherung exportieren und privat aufbewahren. ZIP entpacken und vollständigen öffentlichen Inhalt in Repository-Wurzel übertragen. Keine privaten Projektarchive auf GitHub laden. Die sieben zusammengehörigen Runtime-Dateien sind `index.html`, `app.js`, `sw.js`, `release.json`, `manifest.webmanifest`, `icon-192.png`, `icon-512.png`. `.nojekyll` und übrige Quelldateien ebenfalls übernehmen. Keine Dateien löschen, deren Zweck unbekannt ist. Kein Build/NPM für das ausgelieferte Paket nötig.
2. Auf `main` committen: `feat: integrate TimeLog interaction and update core for alpha.3`. GitHub Pages Deployment prüfen: Settings > Pages > Deploy from branch > main > /(root). Erwartete URL https://lowchukka.github.io/KitchenLog/ (Remote nicht verifiziert).
3. Einmaliger Übergang von alpha.1/2: diese Stände haben noch keinen Update-Button. Alle KitchenLog-Fenster schließen, App in Safari online erneut öffnen, ggf. erneut vollständig schließen und öffnen, bis alpha.3 und Einstellungen > App aktualisieren sichtbar sind. Alte SW-Logik kann den Übergang beeinflussen; keine Website-Daten löschen und App nicht deinstallieren.
4. Neuinstallation: Safari > Teilen > Zum Home-Bildschirm > ggf. Als Web-App öffnen. Ab alpha.3: Einstellungen > App aktualisieren > Nach Updates suchen; bei bestätigter Vorbereitung im iOS-App-Umschalter vollständig schließen und über Home-Bildschirm erneut öffnen. Keine automatische Reload-Funktion.
5. Künftige Releases stets alle sieben Runtime-Dateien gemeinsam veröffentlichen. Service Worker verweigert inkonsistente Dateien, sobald der neue Mechanismus aktiv ist. Nach Erstinstallation Offline-Start und Update mit zwei realen Versionsständen prüfen.

## Bedienung
- Dashboard: 500 ms halten, Kachel ziehen, loslassen. Modulkacheln im Raster horizontal/vertikal, Schnellzugriff/Statistik/Küchenübersicht als Blöcke vertikal. Kartenanordnung unter Einstellungen; Standardanordnung setzt nur Reihenfolge zurück.
- Navigationsleiste: links/rechts wischen, sichtbarer Nachbartab, kein Wrap. Menüplanung: Wochenwechsel per Inhalts-Swipe. Zurück: vom linken Bildschirmrand rechts wischen; ungespeicherter Rezepteditor blockiert. Pfeiltasten bleiben verfügbar.

## Lokal entwickeln
- `python3 -m http.server 8000` im Projektordner; http://localhost:8000/ öffnen. Nicht per file:// öffnen.
- Quellen: `src/`, `index.template.html`, `sw.js`. Bei neuer Version alle Versionsmarker (core, app, HTML-Template, SW, package.json) aktualisieren. `node build-inline.mjs` generiert index.html, app.js, release.json; CSS und JS eingebettet; CSP/Release-Hashes. Keine generierten Dateien manuell verändern.
- `npm test` mit Node >=20: Berechnungen, Migration, Gestenlogik, simulierte Service-Worker-Installation und Update-Manager. `tests/browser_gestures.py` isolierter Chromium-Test (synthetische Touch-Ereignisse, simulierte Speicherung, CSP/Netzwerkstart im Fixture ausgesetzt). `tests/browser_smoke.py` vollständiger HTTP-Test; in Erstellungsumgebung blockiert.

## Datenschutz und Grenzen
- IndexedDB (`KitchenLog-private-v1`) enthält Rezept- und Einstellungsdaten. Kein Server für Nutzerdaten, keine Telemetrie, keine externen Bibliotheken/Fonts. App-Assets werden vom Host geladen. Host kann Zugriffsmetadaten verarbeiten.
- GitHub Pages unter demselben `*.github.io`-Host wie andere Projekte teilt die Origin und damit grundsätzlich Browser-Speicherzugriff. Für echte private Nutzerdaten zuerst separate vertrauenswürdige HTTPS-Origin je App (z.B. eigene Subdomain) und Datenschutzabnahme festlegen. Diese Alpha nur mit synthetischen Testdaten betreiben.
- Export-JSON enthält personenbezogene Inhalte einschließlich Fotos unverschlüsselt; ausschließlich privat und geschützt speichern. Niemals GitHub oder öffentlichen Speicher verwenden. Kein automatischer Cloud-Export. Import validiert Format vor bestätigtem Ersetzen.
- Nur ein Fenster/eine Instanz gleichzeitig verwenden; konkurrierende Schreibvorgänge sind noch nicht abgesichert. Browserdaten können gelöscht werden. Regelmäßig sichern. Kein Schutz gegen kompromittiertes Gerät/Browser/Hosting.
- Fotos werden lokal verarbeitet (maximal 1200 px, JPEG); Originalauflösung wird nicht gespeichert, HEIC-Kompatibilität offen. Keine Demo-Rezepte vorinstalliert. Rezeptversionen, Timer, Protokolle, Inventar, Vorräte, vollständige Menüplanung und Einkaufsliste sind noch nicht implementiert. Die Wochenansicht ist nur eine Gesten-Vorschau.
