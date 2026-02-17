# Logik good_move

# IMPORT:
    # random
    # b.WINNING_COMBINATIONS
    # b.check_win_condition
    # b.check_if_valid

import random as r 
import utils.board as b

# DEF MAKE RANDOM MOVE
# DEF MAKE GOOD MOVE
# input: current_board, KI_player, opponent_player

# IF möglich:
    # Gewinnzug prüfen
    # Blockierzug prüfen
    # Zentrum besetzten (5)
    # Ecken besetzten (1,3,7,9)
# ELSE:
    # Zufälliger Zug


def check_for_potential_win(board: list, player: str) -> int | bool:
    
    # Gewinnzug prüfen für player ist KI oder Gegner
    # Output: Falls möglich, Gewinnzug, sonst None.
    
    # Iteriere durch WINNING_COMBINATIONS
    for combi in b.WINNING_COMBINATIONS: 
        # Zähle, wie viele Felder in der Kombination dem Spieler gehören
            # geht durch die einzelnen Kombinationen in der WINNING_COMPBINATIONS (FOR-SCHLEIFE)
            # checkt im current_board, ob die Felder mit dem Spielstein des Spielers belegt sind
        player_count = sum(1 for i in combi if board[i] == player)
            # TRICK mit 1: ersetzt in jeder einzelnen Kombination den Stein des Spielers mit 1,
                #  z.B. WINNING_COMBINATIONS: (1, 1,' ') (' ', ' ', opponent_mark) (1, ' ' , 1) ...
            ## Am Ende werden alle 1en in einer Kombination addiert.
            
        # Zähle leere Felder, auf dieselbe Art wie belegte Felder
        empty_count = sum(1 for i in combi if board[i] == ' ')

        # Bedingung: Spieler hat 2 Felder in der Kombination und 1 leeres Feld, summe 2 => player_count = 2, empty_count = 1
        # Folge: Spieler gewinnt mit leerem Feld
        if player_count == 2 and empty_count == 1:
            # checkt, welches der drei Felder leer ist
            # item in WINNING_COMBINATION = index in BOARD
            for index in combi:
                if board[index] == ' ':
                    move = index + 1
                    return move  # Gib den move des gewinnenden Zuges zurück
    return None

def make_random_move(current_board: list, KI_name: str) -> int | bool:
    # iteriert durch das aktuelle Spielbrett und sucht die leeren Felder
    empty_cells = [ index for index, cell in enumerate(current_board) if cell == ' '] # liste der indices von leeren Feldern
    # True = wenn die Liste einen Index enthält, dann wähle aus einer dieser Indices zufällig aus
    if empty_cells: #True
        move = r.choice(empty_cells) + 1 # move = Index + 1 (1-9)  
        # doc: choice() kann eine zufällige Auswahl in einer Liste treffen
        print(f"{KI_name} spielt {move}.")
        return move
    # sonst, gibt None zurück. Spielbrett ist wahrscheinlich voll.
    return None 

def make_good_move(current_board: list, current_player_mark: str, opponent_player_mark: str, KI_name_from_main: str) -> int:
    
    # Macht einen intelligenten Spielzug
    # Reihenfolge wichtig!: Gewinnen > Blockieren > Zentrum > Ecken > Zufall.
    
    # 1. Gewinnzug prüfen (KI selbst)
    win_move = check_for_potential_win(current_board, current_player_mark) 
    if win_move is not None:
        return win_move

    # 2. Blockierzug prüfen (Gegner)
    block_move = check_for_potential_win(current_board, opponent_player_mark)
    if block_move is not None:
        return block_move

    # 3. Zentrum besetzen (Feld 4, Index not move)
    if current_board[4] == ' ':
        move = 4 + 1
        return move

    # 4. Ecken besetzen (Felder 0, 2, 6, 8)
    corners = [0, 2, 6, 8]
    corner_moves = [corner for corner in corners if current_board[corner] == ' ']
    if corner_moves:
        move = r.choice(corner_moves) + 1
        return move

    # 5. Zufälliger Zug, falls nichts anderes zutrifft
    return make_random_move(current_board, KI_name_from_main)