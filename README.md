# Schede didattiche

Sito con le dashboard di studio per gli allievi, preparate con il **Laboratorio Schede**.

**Link per gli allievi:** https://lk-66.github.io/Laboratorio-schede-didattiche/

Ogni scheda ha lettura guidata con voce, disegni interattivi, infografica, glossario, flashcard, quiz e, se presenti, mappe mentali e quiz interattivi. Funziona su computer, iPad e telefono (in Safari: Condividi › Aggiungi alla schermata Home).

## Come aggiungere o aggiornare materiale

Dalla pagina stessa: in fondo c'è **🔒 Area docente** (oppure apri il link con `?docente` alla fine).
La prima volta serve una chiave GitHub (token) con permesso **Contents: Read and write** solo su questo repository: la guida è nell'Area docente. La chiave resta salvata solo nel browser in cui la inserisci.

Poi scegli **materia** e **argomento** e carichi:
- dash HTML esportate dal Laboratorio (⬇ Esporta) o altre pagine HTML;
- immagini PNG/JPEG (le foto molto grandi vengono ridotte) e PDF, max 25 MB per file.

Con ✎ ⇄ 🗑 rinomini, sposti o togli un file. Le novità sono visibili dopo 1–2 minuti.
Se carichi di nuovo una dash con lo stesso titolo nello stesso argomento, viene aggiornata e il link resta uguale.

## Struttura

- `index.html` – pagina iniziale (materia → argomento) con l'Area docente; legge `contenuti.json`
- `<materia>/<titolo>.html` – una dashboard per file, funziona anche da sola (es. su Moodle)
- `<materia>/materiali/` – immagini e PDF
- `laboratorio/laboratorio-v3.html` – **copia di riserva** del codice del Laboratorio V3. Funziona solo dentro claude.ai (usa Claude e l'archivio di claude.ai): qui serve come backup e cronologia delle versioni.
- `strumenti/aggiungi_dash.py` – aggiunge una dashboard esportata al sito
