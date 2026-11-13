from collections import deque
class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        res = 0
        h, w = len(grid), len(grid[0])
        no_water, no_land = True, True
        d = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for i in range(h):
            for j in range(w):
                if grid[i][j] == 0:
                    no_water = False
                    q = deque([(i,j)])
                    seen = {(i, j)}
                    tmp = 0
                    while q:
                        for _ in range(len(q)):
                            r, c = q.popleft()
                            if grid[r][c] == 1:
                                res = max(res, tmp)
                                q.clear()
                                break
                            seen.add((r, c))
                            for di, dj in d:
                                m, n = r + di, c + dj
                                if 0 <= m < h and 0 <= n < w and (m, n) not in seen:
                                    q.append((m, n))
                            
                        tmp += 1
                else:
                    no_land = False

        if no_water or no_land:
            return -1
        return res
