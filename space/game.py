"""The Tic Tac Toe engine, taken from the repository's notebook.

Rules, from tic_tac_toc.ipynb: a 3x3 board, two players X and O, a move is valid
only on an empty square inside the board, a win is three of the same symbol in a
row, a column or a diagonal, and a tie is a full board with no win.

The series below picks moves with a xorshift32 generator so the same seed gives
the same numbers here and in the page's JavaScript.
"""

EMPTY = ""


def new_board():
    return [[EMPTY, EMPTY, EMPTY] for _ in range(3)]


def make_move(board, row, col, player_symbol):
    if row < 0 or row > 2 or col < 0 or col > 2:
        return False
    if board[row][col] == EMPTY:
        board[row][col] = player_symbol
        return True
    return False


def check_win(board, player_symbol):
    for row in board:
        if all(square == player_symbol for square in row):
            return True
    for col in range(3):
        if all(board[row][col] == player_symbol for row in range(3)):
            return True
    if all(board[i][i] == player_symbol for i in range(3)):
        return True
    if all(board[i][2 - i] == player_symbol for i in range(3)):
        return True
    return False


def check_tie(board):
    return all(all(square != EMPTY for square in row) for row in board)


def available(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == EMPTY]


MASK = 0xFFFFFFFF


def xorshift(state):
    state ^= (state << 13) & MASK
    state ^= state >> 17
    state ^= (state << 5) & MASK
    return state & MASK


def play_random_game(state):
    board = new_board()
    players = ["X", "O"]
    turn = 0
    while True:
        symbol = players[turn]
        spots = available(board)
        state = xorshift(state)
        row, col = spots[state % len(spots)]
        make_move(board, row, col, symbol)
        if check_win(board, symbol):
            return symbol, state
        if check_tie(board):
            return "tie", state
        turn = 1 - turn


def play_random_series(games, seed=7):
    state = seed & MASK or 1
    counts = {"X": 0, "O": 0, "tie": 0}
    for _ in range(games):
        result, state = play_random_game(state)
        counts[result] += 1
    return counts
