# Tic-Tac-Toe / Drei gewinnt

# --- GLOBALE VARIABLEN ---
# im Modul board

# --- IMPORTIERE FUNKTIONEN ---

import utils.board as b 
import utils.KI as k

# --- SPIELSTEUERUNG ---

def main():
    
    # Intro
    
    print(f"{'-':-<50}")
    print(f"{'TIC TAC TOE':-^50}")
    print(f"{'-':-<50}")
    P1_name = input("Hallo, wie ist dein Name? ")
    KI_name = "Amarildo"
    b.draw_amarildo()

    player_names = {"P1": P1_name, "P2": KI_name}   # Spielernamen einer Variablen zugeordnet
    player_keys_reverse = {P1_name: "P1", KI_name: "P2"} # Wörterbuch zum Spielerwechsel abhängig vom Gewinner

    scores = {"P1": 0, "P2": 0}

    # Kommuniziert, welche Steine zu welchem Spieler gehören
    print(f"User: {P1_name}, {b.PLAYER_MARKS['P1']} ")
    print(f"KI: {KI_name}, {b.PLAYER_MARKS['P2']}")

    active_player_key = "P1" # P1:user beginnt

    while True:
        current_board = b.clear_board()
        b.draw_board(current_board)

        game_over = False
        while not game_over:
            current_player_name = player_names[active_player_key]
            current_player_mark = b.PLAYER_MARKS[active_player_key]

            while True:
                if active_player_key == "P1": # User spielt
                    move = b.get_player_move(current_player_name)
                    if b.check_if_valid(current_board, move):           
                        current_board[move - 1] = current_player_mark
                        break
            
                else: # KI spielt
                    print(f"{current_player_name} macht einen Zug...")
                    opponent_player_mark = b.PLAYER_MARKS["P1" if active_player_key == "P2" else "P2"]
                    move = k.make_good_move(current_board, current_player_mark, opponent_player_mark, KI_name)
                    if move is not None:
                        current_board[move-1] = current_player_mark # hier brauche ich den INDEX! = move - 1
                        break
                    else:
                        # Sicher ist sicher, aber sollte nicht passieren.
                        print(f"{KI_name} konnte keinen gültigen Zug finden.")
                        break
                    
            b.draw_board(current_board)
            winner = b.check_win_condition(current_board, player_names)

            if winner:
                print(f"{winner} hat gewonnen." if winner != "Unentschieden. Das Brett ist voll!" else winner)
                scores = b.scorecounter(winner, P1_name, KI_name, scores)
                game_over = True

                # Spielerwechsel und bestimme den nächsten Startspieler
                if winner in player_keys_reverse: # Prüfen, ob es ein tatsächlicher Spieler ist
                    # Der Verlierer der aktuellen Runde beginnt die nächste
                    winning_player_key = player_keys_reverse[winner]
                    active_player_key = "P2" if winning_player_key == "P1" else "P1"
                    print(f"{winner} hat gewonnen. In der nächsten Runde beginnt {player_names[active_player_key]}.")
                else: # Wenn es ein Unentschieden ist, bleibt der Startspieler gleich
                    pass # Bleibt der Startspieler von der vorherigen Runde
                game_over = True
        
            else:
                # Spielerwechsel für die nächste Runde, wenn das Spiel noch läuft
                active_player_key = "P2" if active_player_key == "P1" else "P1"


        go_play = input("Möchtest du nochmal spielen? (j/n) ").lower()
        if go_play != "j":
            print("Ok, bis zum nächsten Mal.")
            break

main()