# --- GLOBALE VARIABLEN ---

BOARD_SIZE = 9
EMPTY_CELL = " "
PLAYER_MARKS = {"P1": "o", "P2": "x"}
WINNING_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Horizontale
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Vertikale
    (0, 4, 8), (6, 4, 2)              # Diagonale
]

# --- FUNKTIONEN ---

def draw_board(board: list):
    
    # Zeichnet das Spielbrett in der Konsole.
    
    space = " "
    print(f"\n{board[0]:^5} | {board[1]:^5} | {board[2]:^5}   Wähle: 1 | 2 | 3")
    print(f"{space:-<5} | {space:-<5} | {space:-<5}   {space:<6}{space:-<3}|{space:-<3}|{space:-<3}")
    print(f"{board[3]:^5} | {board[4]:^5} | {board[5]:^5}   Wähle: 4 | 5 | 6")
    print(f"{space:-<5} | {space:-<5} | {space:-<5}   {space:<6}{space:-<3}|{space:-<3}|{space:-<3}")
    print(f"{board[6]:^5} | {board[7]:^5} | {board[8]:^5}   Wähle: 7 | 8 | 9")
    print(" ")

def clear_board() -> list:

    # Initialisiert ein leeres Spielbrett.

    return [EMPTY_CELL] * BOARD_SIZE

def check_if_valid(board: list, move: int) -> bool:
    
    # Prüft, ob der gewählte Zug gültig ist (innerhalb des Bereichs und Feld frei).
    
    if not 1 <= move <= BOARD_SIZE:
        print("Index Error. Ungültige Eingabe. Bitte wähle eine Zahl zwischen 1 und 9.")
        return False
    if board[move - 1] != EMPTY_CELL:
        print("Feld ist belegt. Bitte wähle ein anderes.")
        return False
    return True

def get_player_move(player_name: str) -> int:
    
    # Fordert den Spieler zur Eingabe auf und validiert diese.
    
    while True:
        try:
            move = int(input(f"{player_name}, wo möchtest du spielen? [1-9] "))
            return move
        except ValueError:
            print("Value Error. Ungültige Eingabe. Bitte gib eine ganze Zahl zwischen 1 und 9 ein.")
        except Exception as e:
            print(f"Ein unerwarteter Fehler ist aufgetreten: {e}.")

def check_win_condition(board: list, player_names: dict) -> str | None:
    
    # Prüft, ob ein Spieler gewonnen hat oder ob es ein Unentschieden ist.
    
    for player_key, mark in PLAYER_MARKS.items():
        for combo in WINNING_COMBINATIONS:
            if all(board[i] == mark for i in combo):
                return player_names[player_key]

    if all(cell != EMPTY_CELL for cell in board):
        return "Unentschieden. Das Brett ist voll!"

    return None

def scorecounter(winner: str, P1_name: str, KI_name: str, scores: dict) -> dict:
    
    # Aktualisiert die Punkte des Gewinners und zeigt den Spielstand an.
    
    if winner == P1_name:
        scores["P1"] += 1
    elif winner == KI_name:
        scores["P2"] += 1

    print(f"{'-':-<50}")
    print(f"{'SCOREBOARD':-^50}")
    print(f"{'-':-<50}")
    print(f"{P1_name:<10} {scores['P1']:^30}")
    print(f"{KI_name:<10} {scores['P2']:^30}")
    print(f"{'-':-<50}")
    return scores

def draw_amarildo():
    print(r'''
                         ,---------------------------------------.
                        ( Hi, ich bin Amarildo! Lass uns spielen. )
                         `---------------------------------------'
                ,---'. ----'
       .-'  '-.       
      /        )                                 
      |  C   o( 
       \       >      
        )  \  /      ..`'
     .-._ / `'      /////     
    / _    \       ( | /
    |/ )    \\     / _,
    / /      |\   / /
   / /       | \ / /
  (  )       /\ ' /
   \ \      (  `-'
    \ \      Y 
    /\ `-.   |
    |(   ^'  |
    \ \\\\  /
     `-    f|
       |   ||
       |   f/
       j   /
       |   )
       |  |
       /  |
       f  |
       \  |
        | |&
       (   `-._,
        -^-----'  
    (source: https://ascii.co.uk/art)
''')