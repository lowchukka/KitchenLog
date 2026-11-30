# Changelog

## 0.1.0-alpha.3 – Log App Core (30.11.2026)
- Vorgabe: TimeLog PWA 3.0.95 als Funktions-/Bedienreferenz (nicht als verbindliche Farbvorgabe). Eigenständiges KitchenLog, kein externer Laufzeitcode. `src/family-core.js` bündelt Gesten, `src/update-manager.js` die Update-Funktion.
- Einstellungen > App aktualisieren: MessageChannel-Version und Controller-Übernahme; serialisierte Prüfung, Sperre bei offenem Formular/Speichern/Import, Statusmeldungen, manuelles Schließen/Öffnen statt reload. Wartender Worker verweigert explizite Aktivierung bei mehreren KitchenLog-Fenstern. Erstinstallation und automatische Aktivierung nach Schließen aller alten Fenster folgen dem Service-Worker-Lebenszyklus.
- `sw.js` prüft Release-Versionen sowie SHA-256 aller sechs Programmdateien über `release.json`. Vollständige Prüfung vor Cache-Befüllung; neuer Cache erst für aktivierten Worker; Cache-first für App-Shell, keine fremden App-Caches anfassen. Root-`app.js` entspricht dem eingebetteten Modul in `index.html`; `build-inline.mjs` prüft Versionsgleichheit und erstellt beide Dateien/Release-Manifest.
- Long-Press/Drag-and-drop: Modulkacheln horizontal/vertikal, zusammengehörige Dashboard-Abschnitte vertikal; 500/10/12 ms bzw. px, 48 % Deckkraft, 4 px Marker, 190 ms ease-out, 65 px Scrollzone, 700 ms Klicksperre. Pfeiltasten als barrierearme Alternative beibehalten. Kein spezielles TimeLog-Kachelpaar im bisherigen KitchenLog-Datenmodell; spätere Paare erst bei Einführung definieren.
- Navigation-Swipe zwischen sichtbaren Tabs ohne Wrap, Wochen-Swipe in Menüplanung (nur Kalender-Vorschau, keine Planungsdaten), interner Zurück-Swipe inkl. Schutz ungespeicherter Rezeptänderungen; 65/12/24 px, Verhältnis 1,6:1, 500 ms Klicksperre; gemeinsame Ein-Finger-Gestensteuerung.
- Darstellungspräferenzen inkl. unabhängiger homeModules/homeSections zusätzlich in KitchenLog.presentation.v1 (LocalStorage); IndexedDB-Snapshot bleibt konsistente Quelle für Backup/Restore. Vorhandene Reihenfolge/Sichtbarkeit/Theme bleiben erhalten, fehlende neue IDs werden ergänzt. Neue optionale settings.sections mit Default für alte Daten; Schema 1 und DB-Name unverändert. Reset nur Reihenfolge, keine Sichtbarkeit/Rezepte/Farben.
- Kein automatischer Nutzer-Cloud-Upload; nur Programmdateien werden angefragt. Keine Änderung der Rezept-/Berechnungsfunktionen oder bisherigen Farbwerte.
- Tests: 17 Node-Testgruppen bestanden; Syntax, eingebettetes JS, CSP-Hashes, Release-Hashes bestanden; isolierter Chromium-DOM-Gestentest mit simuliertem Speicher bestanden. Vollständiger Browser-Smoke-Test weiterhin administrativ blockiert. Reales iOS, Service-Worker-Lebenszyklus, Offline/Update und Datenschutz nicht abgenommen.
- Neue Dateien: app.js, release.json, src/family-core.js, src/update-manager.js, tests/family.test.js, tests/update.test.js, tests/worker.test.js, tests/browser_gestures.py. Keine bekannten entfernten/umbenannten Dateien. Remote-Stand nicht abrufbar.
- Commit: `feat: integrate TimeLog interaction and update core for alpha.3`.

## 0.1.0-alpha.2 – Startkorrektur
- iPhone-Feedback zu alpha.1: nur unformatierter Splashscreen; Start fehlgeschlagen. Vermutung fehlende oder nicht geladene CSS/JS-Dateien; veröffentlichte Pfade nicht überprüfbar.
- CSS und JS in `index.html` eingebettet (reproduzierbar mit `build-inline.mjs`, CSP SHA-256-Hashes). Start nicht mehr von `src/` abhängig.
- Manifest, Service Worker und App-Icons als Root-Dateien. Online-Navigation netzwerkpriorisiert, Offline-Fallback und Cache-Version alpha.2. Start-Hinweis ergänzt.
- Keine Funktions- oder Datenbankschemaänderung; bisherige Quelldateien bleiben erhalten.
- Commit: `fix: bundle KitchenLog startup assets for alpha.2`. Keine Dateien entfernt oder umbenannt; Root-Icons sind zusätzliche Kopien.

# Changelog

## 0.1.0-alpha.1 — 2026-11-30
- Initiale PWA mit Professional Kitchen (C), hell/dunkel/System, Splashscreen, App-Icon, Dashboard mit Statistik und persistenter Kachelreihenfolge/Sichtbarkeit.
- Rezeptverwaltung, Zutaten und Gruppen, Schritte, lokale Fotos, Suche, Kategorien, Tags, Favoriten, Duplizieren, Archivieren und Löschen.
- Portions-/Ausbeuteskalierung inkl. fester Zutaten und unbezifferter Mengen; Pizzateigrechner für direkten Teig.
- Lokale IndexedDB, JSON-Export/-Import mit Schema-Validierung, bestätigte Löschung, Service Worker und Manifest.
- Platzhalter für sechs noch nicht implementierte Module. Keine Freigabe. Keine bekannten entfernten/umbenannten Dateien; Remote-Stand nicht verifiziert.
