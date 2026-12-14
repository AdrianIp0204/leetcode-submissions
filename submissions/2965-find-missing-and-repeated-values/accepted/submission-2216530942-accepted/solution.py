class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        seen = set()
        a = b = 1
        for i in range(n):
            for j in range(n):
                if grid[i][j] in seen:
                    a = grid[i][j]
                seen.add(grid[i][j])
        while b in seen:
            b += 1
        return [a,b]
