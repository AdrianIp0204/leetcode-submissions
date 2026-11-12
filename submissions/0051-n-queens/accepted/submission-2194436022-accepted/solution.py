class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        columns, positive, negative = set(), set(), set()
        res = []
        path = []
        def search(r):
            nonlocal res
            if r == n:
                res.append(path.copy())
                return
            for i in range(n):
                pos, neg = r + i, r - i
                if i not in columns and pos not in positive and neg not in negative:
                    positive.add(pos)
                    negative.add(neg)
                    columns.add(i)
                    path.append(f"{'.'*i}Q{'.'*(n-i-1)}")
                    search(r+1)
                    path.pop()
                    positive.remove(pos)
                    negative.remove(neg)
                    columns.remove(i)

        search(0)
        return res
