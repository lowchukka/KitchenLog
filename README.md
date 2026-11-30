# KitchenLog 0.1.0-alpha.2

Korrektur des nicht freigegebenen PWA-Teststands. Keine native iOS-App und keine App-Store-Installation. Nur synthetische Testdaten verwenden.

## Bereitstellung
1. Inhalt des ZIP entpacken und in die Wurzel des Repositorys kopieren. Für den Betrieb müssen nur index.html, manifest.webmanifest, sw.js, icon-192.png und icon-512.png in der Wurzel liegen. index.html enthält CSS und JavaScript vollständig. Die übrigen Dateien sind Entwicklungsquellcode und Dokumentation; bei Bedarf separat übertragen. Ordnerstruktur und vorhandene notwendige Repository-Konfigurationen erhalten; ZIP selbst nicht hochladen. Es sind keine zu entfernenden oder umbenannten Dateien bekannt; der aktuelle Remote-Stand war nicht abrufbar.
2. Auf `main` committen: `fix: bundle KitchenLog startup assets for alpha.2`.
3. GitHub Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save. Alternativ ein eigener HTTPS-Host. Kein Build und keine npm-Installation nötig. Erwartete URL bei Standardkonfiguration: https://lowchukka.github.io/KitchenLog/ (nicht als erreichbar verifiziert).
4. Auf iPhone in Safari öffnen → Teilen → Zum Home-Bildschirm → ggf. „Als Web-App öffnen“ einschalten → Hinzufügen. Nach erfolgreicher Service-Worker-Installation offline ausprobieren. Updates: nach erfolgreichem Pages-Deployment alle KitchenLog-Fenster schließen, in Safari online erneut öffnen und ggf. nochmals neu laden. Keine Website-Daten löschen. Die URL bzw. Origin nicht ohne vorheriges privates Datenbackup ändern.

## Lokal entwickeln
- `python3 -m http.server 8000` im Projektordner; http://localhost:8000/ öffnen. Nicht per file:// öffnen (Service Worker und Datenbank benötigen Browser-Origin).
- Nach Änderungen an `src/` oder `index.template.html`: `node build-inline.mjs` regeneriert die fertige Startdatei samt CSP-Hashes. Keine Änderung direkt an generiertem Code ohne Abgleich mit den Quellen.
- `npm test` mit Node.js >= 20 (keine externen Pakete).
- Browser-Smoke-Test-Skript liegt in `tests/browser_smoke.py`, benötigt Python Playwright mit installiertem Chromium und laufenden HTTP-Server; siehe Skript. In der Erstellungsumgebung blockierte die Browser-Richtlinie die Navigation; kein bestandener Browser-Test.

## Datenschutz und Grenzen
- IndexedDB (`KitchenLog-private-v1`) enthält Rezept- und Einstellungsdaten. Kein Server für Nutzerdaten, keine Telemetrie, keine externen Bibliotheken/Fonts. App-Assets werden vom Host geladen. Host kann Zugriffsmetadaten verarbeiten.
- GitHub Pages unter demselben `*.github.io`-Host wie andere Projekte teilt die Origin und damit grundsätzlich Browser-Speicherzugriff. Für echte private Nutzerdaten zuerst separate vertrauenswürdige HTTPS-Origin je App (z.B. eigene Subdomain) und Datenschutzabnahme festlegen. Diese Alpha nur mit synthetischen Testdaten betreiben.
- Export-JSON enthält personenbezogene Inhalte einschließlich Fotos unverschlüsselt; ausschließlich privat und geschützt speichern. Niemals GitHub oder öffentlichen Speicher verwenden. Kein automatischer Cloud-Export. Import validiert Format vor bestätigtem Ersetzen.
- Nur ein Fenster/eine Instanz gleichzeitig verwenden; konkurrierende Schreibvorgänge sind noch nicht abgesichert. Browserdaten können gelöscht werden. Regelmäßig sichern. Kein Schutz gegen kompromittiertes Gerät/Browser/Hosting.
- Fotos werden lokal verarbeitet (maximal 1200 px, JPEG); Originalauflösung wird nicht gespeichert, HEIC-Kompatibilität offen. Keine Demo-Rezepte vorinstalliert. Rezeptversionen, Timer, Protokolle, Inventar, Vorräte, Menüplanung und Einkaufsliste sind noch nicht implementiert.
