from typing import List

"""
If any row/col/diag sums to 3 → A wins  
If any row/col/diag sums to -3 → B wins
"""


def tic_tac_toe(moves: List[List[int]]) -> str:
    rows = [0] * 3
    cols = [0] * 3
    diag = 0
    anti_diag = 0
    for i, (r, c) in enumerate(moves):
        player = 1 if i % 2 == 0 else -1  # A: +1, B: -1
        rows[r] += player
        cols[c] += player
        if r == c:
            diag += player
        if r + c == 2:
            anti_diag += player
        if (
            abs(rows[r]) == 3
            or abs(cols[c]) == 3
            or abs(diag) == 3
            or abs(anti_diag) == 3
        ):
            return "A" if player == 1 else "B"
    return "Draw" if len(moves) == 9 else "Pending"


moves = [[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]
tic_tac_toe(moves)
