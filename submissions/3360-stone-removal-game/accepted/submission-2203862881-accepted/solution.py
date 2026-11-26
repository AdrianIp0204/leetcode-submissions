class Solution:
    def canAliceWin(self, n: int) -> bool:
        res = False
        curr = 10
        while n >= curr:
            res = not res
            n -= curr
            curr -= 1
        return res
