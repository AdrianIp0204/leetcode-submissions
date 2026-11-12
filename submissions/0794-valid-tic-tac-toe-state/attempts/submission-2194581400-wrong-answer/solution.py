class Solution:
    def validTicTacToe(self, board: list[str]) -> bool:
        for p in ['X','O']:
            if any(
                    (
                    any(row == p*3 for row in board),
                    any(all(board[j][i] == p for j in range(3)) for i in range(3)),
                    any(
                        (board[0][0] == p and board[1][1] == p and board[2][2] == p,
                        board[0][2] == p and board[1][1] == p and board[2][0] == p)
                    ))
                ):
                return False
        mapp = defaultdict(int)
        for row in board:
            for c in row:
                mapp[c] += 1
        if mapp['O'] != mapp['X'] and mapp['O'] != mapp['X'] - 1:
            return False
        return True
