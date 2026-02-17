
# 🎮 Tic‑Tac‑Toe (Drei gewinnt)

Ein klassisches Tic‑Tac‑Toe‑Spiel für die Konsole – mit einem menschlichen Spieler gegen eine einfache, aber solide KI.
Das Projekt ist modular aufgebaut und eignet sich sowohl zum Spielen als auch zum Lernen über Python‑Strukturierung, Spiellogik und KI‑Entscheidungsfindung.

---

## 📌 Features

- Spieler vs. KI („Amarildo“)
- Dynamisches Spielfeld mit ASCII‑Grafik
- KI, die sinnvolle Züge berechnet (Blocken, Gewinnen, Strategie)
- Punktesystem über mehrere Runden
- Automatischer Startspielerwechsel abhängig vom Gewinner
- Eingabevalidierung und robuste Spielflusskontrolle
- Saubere Modulstruktur (`utils/board.py` und `utils/KI.py`)

---

## 🗂️ Projektstruktur

```
Tic Tac Toe/
│ main.py
│
└── utils/
├── board.py   # Spielfeld, Darstellung, Eingaben, Regeln
├── KI.py      # KI-Logik und Zugberechnung
└──  **init** .py
```

---

## ▶️ Spiel starten

Stelle sicher, dass du Python 3 installiert hast.

Im Projektordner:

---
```bash
python main.py
---
---

## 🧠 Spielprinzip

* Der Benutzer spielt als  **P1** .
* Die KI „Amarildo“ spielt als  **P2** .
* Gespielt wird abwechselnd, beginnend mit dem Menschen.
* Nach jeder Runde:
  * Der Gewinner erhält einen Punkt.
  * Der **Verlierer** beginnt die nächste Runde.
  * Bei Unentschieden bleibt der Startspieler gleich.
* Das Spiel kann beliebig oft wiederholt werden.

---

## 🧩 Wichtige Module

### `utils/board.py`

Enthält u. a.:

* `draw_board(board)` – Zeichnet das Spielfeld
* `clear_board()` – Erstellt ein leeres Spielfeld
* `get_player_move(name)` – Fragt den Spieler nach einem Zug
* `check_if_valid(board, move)` – Prüft, ob ein Zug erlaubt ist
* `check_win_condition(board, player_names)` – Prüft Sieg/Unentschieden
* `scorecounter(winner, P1_name, KI_name, scores)` – Aktualisiert Punkte
* `PLAYER_MARKS` – Zuordnung der Spielsymbole

### `utils/KI.py`

Enthält:

* `make_good_move(board, my_mark, opponent_mark, KI_name)`Berechnet einen sinnvollen KI‑Zug (Gewinnen, Blocken, Strategie).

---

## 🕹️ Beispielablauf

1. Spieler gibt seinen Namen ein.
2. Das Spielfeld wird angezeigt.
3. Spieler und KI setzen abwechselnd ihre Zeichen.
4. Nach einem Sieg oder Unentschieden wird das Ergebnis angezeigt.
5. Der Spieler entscheidet, ob er erneut spielen möchte.

---

## 💡 Erweiterungsmöglichkeiten

* Schwierigkeitsgrade für die KI
* Minimax‑Algorithmus
* GUI (z. B. mit Tkinter oder Pygame)
* Online‑Multiplayer
* Logging oder Replay‑Funktion

---

## 📄 Lizenz

MIT License

---

## ⭐ Feedback & Beiträge

Pull Requests, Issues und Vorschläge sind jederzeit willkommen.

Viel Spaß beim Spielen und Weiterentwickeln!
