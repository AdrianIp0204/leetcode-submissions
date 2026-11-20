class Solution:
    def removeZeros(self, n: int) -> int:
        res = 0
        for c in str(n):
            if c != '0':
                res = res * 10 + int(c)
        return res
