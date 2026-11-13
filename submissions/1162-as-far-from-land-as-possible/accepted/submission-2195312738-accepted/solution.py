from collections import deque
class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        n = len(grid)
        q = deque()

        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    q.append((i, j))
        
        if len(q) == 0 or len(q) == n * n:
            return -1

        res = -1
        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                for di, dj in d:
                    r, c = i + di, j + dj
                    if 0 <= r < n and 0 <= c < n and grid[r][c] == 0:
                        grid[r][c] = 1
                        q.append((r, c))
            res += 1

        return res
