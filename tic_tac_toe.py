"""
╔══════════════════════════════════════╗
║       🎮  TIC-TAC-TOE  🎮          ║
║     A Classic Game in Python         ║
╚══════════════════════════════════════╝
"""

import os
import random
import time

# ─── ANSI Color Codes ───────────────────────────────────────────
class Colors:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BG_DARK = "\033[40m"


# ─── Game State ─────────────────────────────────────────────────
board = [" "] * 9
current_player = "X"
scores = {"X": 0, "O": 0, "Draw": 0}
game_mode = 1  # 1 = PvP, 2 = PvC


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def colored_piece(piece):
    """Return a colored game piece."""
    if piece == "X":
        return f"{Colors.CYAN}{Colors.BOLD} X {Colors.RESET}"
    elif piece == "O":
        return f"{Colors.MAGENTA}{Colors.BOLD} O {Colors.RESET}"
    else:
        return f"{Colors.DIM} · {Colors.RESET}"


def display_board():
    """Display the game board with a stylish layout."""
    clear_screen()

    print()
    print(f"  {Colors.YELLOW}{Colors.BOLD}╔══════════════════════════════╗{Colors.RESET}")
    print(f"  {Colors.YELLOW}{Colors.BOLD}║      🎮  TIC-TAC-TOE  🎮    ║{Colors.RESET}")
    print(f"  {Colors.YELLOW}{Colors.BOLD}╚══════════════════════════════╝{Colors.RESET}")
    print()

    # Scoreboard
    mode_label = "Player vs Player" if game_mode == 1 else "Player vs Computer"
    print(f"  {Colors.DIM}Mode: {mode_label}{Colors.RESET}")
    print(f"  {Colors.CYAN}Player X: {scores['X']}{Colors.RESET}  │  "
          f"{Colors.MAGENTA}Player O: {scores['O']}{Colors.RESET}  │  "
          f"{Colors.YELLOW}Draws: {scores['Draw']}{Colors.RESET}")
    print()

    # Board
    sep = f"  {Colors.WHITE}───┼───┼───{Colors.RESET}"
    for row in range(3):
        cells = []
        for col in range(3):
            idx = row * 3 + col
            if board[idx] == " ":
                cells.append(f"{Colors.DIM} {idx + 1} {Colors.RESET}")
            else:
                cells.append(colored_piece(board[idx]))
        print(f"  {cells[0]}{Colors.WHITE}│{Colors.RESET}{cells[1]}{Colors.WHITE}│{Colors.RESET}{cells[2]}")
        if row < 2:
            print(sep)

    print()
    # Current turn indicator
    color = Colors.CYAN if current_player == "X" else Colors.MAGENTA
    label = current_player
    if game_mode == 2 and current_player == "O":
        label = "O (Computer)"
    print(f"  {color}{Colors.BOLD}▶ {label}'s turn{Colors.RESET}")
    print()


def check_winner():
    """Check if there is a winner. Returns 'X', 'O', 'Draw', or None."""
    win_combos = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
        (0, 4, 8), (2, 4, 6),              # diagonals
    ]
    for a, b, c in win_combos:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    if " " not in board:
        return "Draw"
    return None


def get_player_move():
    """Get a valid move from the human player."""
    while True:
        try:
            move = input(f"  {Colors.GREEN}Enter position (1-9): {Colors.RESET}").strip()
            if move.lower() == "q":
                return -1  # quit signal
            move = int(move) - 1
            if 0 <= move <= 8 and board[move] == " ":
                return move
            else:
                print(f"  {Colors.RED}⚠  Invalid move! Choose an empty spot (1-9).{Colors.RESET}")
        except ValueError:
            print(f"  {Colors.RED}⚠  Please enter a number between 1 and 9.{Colors.RESET}")


def computer_move():
    """Simple AI: tries to win, then block, then takes center, then random."""
    # 1. Try to win
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if check_winner() == "O":
                board[i] = " "
                return i
            board[i] = " "

    # 2. Block opponent
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if check_winner() == "X":
                board[i] = " "
                return i
            board[i] = " "

    # 3. Take center
    if board[4] == " ":
        return 4

    # 4. Take a corner
    corners = [0, 2, 6, 8]
    random.shuffle(corners)
    for c in corners:
        if board[c] == " ":
            return c

    # 5. Take any available
    available = [i for i in range(9) if board[i] == " "]
    return random.choice(available)


def display_result(result):
    """Show the game result with flair."""
    display_board()
    print()
    if result == "Draw":
        print(f"  {Colors.YELLOW}{Colors.BOLD}🤝  It's a DRAW!  🤝{Colors.RESET}")
    else:
        color = Colors.CYAN if result == "X" else Colors.MAGENTA
        label = f"Player {result}"
        if game_mode == 2 and result == "O":
            label = "Computer (O)"
        print(f"  {color}{Colors.BOLD}🏆  {label} WINS!  🏆{Colors.RESET}")
    print()


def choose_mode():
    """Let the player choose the game mode."""
    clear_screen()
    print()
    print(f"  {Colors.YELLOW}{Colors.BOLD}╔══════════════════════════════╗{Colors.RESET}")
    print(f"  {Colors.YELLOW}{Colors.BOLD}║      🎮  TIC-TAC-TOE  🎮    ║{Colors.RESET}")
    print(f"  {Colors.YELLOW}{Colors.BOLD}╚══════════════════════════════╝{Colors.RESET}")
    print()
    print(f"  {Colors.WHITE}{Colors.BOLD}Choose Game Mode:{Colors.RESET}")
    print()
    print(f"  {Colors.CYAN}  [1]  👥  Player vs Player{Colors.RESET}")
    print(f"  {Colors.MAGENTA}  [2]  🤖  Player vs Computer{Colors.RESET}")
    print(f"  {Colors.RED}  [Q]  🚪  Quit{Colors.RESET}")
    print()

    while True:
        choice = input(f"  {Colors.GREEN}Your choice: {Colors.RESET}").strip().lower()
        if choice == "1":
            return 1
        elif choice == "2":
            return 2
        elif choice == "q":
            return 0
        else:
            print(f"  {Colors.RED}⚠  Please enter 1, 2, or Q.{Colors.RESET}")


def play_game():
    """Run one game of Tic-Tac-Toe."""
    global board, current_player
    board = [" "] * 9
    current_player = "X"

    while True:
        display_board()

        if game_mode == 2 and current_player == "O":
            # Computer's turn
            print(f"  {Colors.DIM}Computer is thinking...{Colors.RESET}")
            time.sleep(0.6)
            move = computer_move()
        else:
            move = get_player_move()
            if move == -1:
                return False  # player quit

        board[move] = current_player
        result = check_winner()

        if result:
            scores[result] += 1
            display_result(result)
            return True

        current_player = "O" if current_player == "X" else "X"


def main():
    """Main entry point."""
    global game_mode

    # Enable ANSI colors on Windows
    if os.name == "nt":
        os.system("")

    while True:
        mode = choose_mode()
        if mode == 0:
            break
        game_mode = mode

        while True:
            keep_playing = play_game()
            if not keep_playing:
                break

            choice = input(f"  {Colors.GREEN}Play again? (y/n): {Colors.RESET}").strip().lower()
            if choice != "y":
                break


    clear_screen()
    print()
    print(f"  {Colors.YELLOW}{Colors.BOLD}╔══════════════════════════════╗{Colors.RESET}")
    print(f"  {Colors.YELLOW}{Colors.BOLD}║    Thanks for playing! 👋    ║{Colors.RESET}")
    print(f"  {Colors.YELLOW}{Colors.BOLD}╚══════════════════════════════╝{Colors.RESET}")
    print()
    print(f"  {Colors.DIM}Final Scores:{Colors.RESET}")
    print(f"  {Colors.CYAN}Player X: {scores['X']}{Colors.RESET}  │  "
          f"{Colors.MAGENTA}Player O: {scores['O']}{Colors.RESET}  │  "
          f"{Colors.YELLOW}Draws: {scores['Draw']}{Colors.RESET}")
    print()


if __name__ == "__main__":
    main()
