# Changelog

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
