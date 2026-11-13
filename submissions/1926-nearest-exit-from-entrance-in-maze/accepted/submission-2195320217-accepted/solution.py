from collections import deque
class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        q = deque([tuple(entrance)])
        seen = {tuple(entrance)}
        res = 0
        d = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        h, w = len(maze)-1, len(maze[0])-1
        while q:
            res += 1
            for _ in range(len(q)):
                i, j = q.popleft()
                for di, dj in d:
                    r, c = i + di, j + dj
                    if 0 <= r <= h and 0 <= c <= w and maze[r][c] != '+' and (r,c) not in seen:
                        if r == h or c == w or r == 0 or c == 0:
                            return res
                        q.append((r, c))
                        seen.add((r, c))
        return -1
