class Solution:
    def totalNQueens(self, n: int) -> int:
        pos, neg = set(), set()
        columns = set()
        res = 0
        def search(r):
            nonlocal res
            if r == n:
                res += 1
                return
            for i in range(n):
                po = r+i
                ne = r-i
                if i not in columns and po not in pos and ne not in neg:
                    columns.add(i)
                    pos.add(po)
                    neg.add(ne)
                    search(r + 1)
                    columns.remove(i)
                    pos.remove(po)
                    neg.remove(ne)
        search(0)
        return res
