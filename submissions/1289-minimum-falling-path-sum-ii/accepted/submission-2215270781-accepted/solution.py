class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        size = len(grid)
        tmp = tuple()
        neg1 = neg2 = (float('inf'), -1)
        for j, n in enumerate(grid[-1]):
            if n < neg1[0]:
                neg1, neg2 = (n, j), neg1
            elif n < neg2[0]:
                neg2 = (n, j)
        tmp = (neg1[1], neg1[0], neg2[0])

        for i in range(size-2, -1, -1):
            neg1 = neg2 = (float('inf'), -1)
            for j in range(size):
                grid[i][j] += tmp[1] if tmp[0] != j else tmp[2]
                curr = grid[i][j]
                if curr < neg1[0]:
                    neg1, neg2 = (curr, j), neg1
                elif curr < neg2[0]:
                    neg2 = (curr, j)
            tmp = (neg1[1], neg1[0], neg2[0])


        return min(grid[0])
