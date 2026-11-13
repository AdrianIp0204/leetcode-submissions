class Solution:
    def numRookCaptures(self, board: list[list[str]]) -> int:
        res = 0

        for i in range(8):
            for j in range(8):
                if board[i][j] == 'R':
                    break
            if board[i][j] == 'R':
                break
                

        for r in range(i-1, -1, -1):
            if board[r][j] == 'p':
                res += 1
                break
            elif board[r][j] == 'B':
                break

        for r in range(i+1, 8):
            if board[r][j] == 'p':
                res += 1
                break
            elif board[r][j] == 'B':
                break

        for c in range(j+1, 8):
            if board[i][c] == 'p':
                res += 1
                break
            elif board[i][c] == 'B':
                break

        for c in range(j-1, -1, -1):
            if board[i][c] == 'p':
                res += 1
                break
            elif board[i][c] == 'B':
                break

        return res
