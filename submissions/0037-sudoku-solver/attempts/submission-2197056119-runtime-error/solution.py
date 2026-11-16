from collections import deque
class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        q = deque()

        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    board[i][j] = {'1','2','3','4','5','6','7','8','9'}
                else:
                    q.append((i, j, board[i][j]))    
        
        while q:
            r, c, val = q.popleft()

            for i in range(9):
                if isinstance(board[i][c], set):
                    board[i][c].discard(val)
                    if len(board[i][c]) == 1:
                        board[i][c] = board[i][c].pop()
                        q.append((i, c, board[i][c]))

            for j in range(9):
                if isinstance(board[r][j], set):
                    board[r][j].discard(val)
                    if len(board[r][j]) == 1:
                        board[r][j] = board[r][j].pop()
                        q.append((r, j, board[r][j]))

            startR = (r // 3) * 3
            startC = (c // 3) * 3

            for i in range(startR, startR + 3):
                for j in range(startC, startC + 3):
                    if isinstance(board[i][j], set):
                        board[i][j].discard(val)
                        if len(board[i][j]) == 1:
                            board[i][j] = board[i][j].pop()
                            q.append((i, j, board[i][j]))
