class Solution:
    def sumAndMultiply(self, n: int) -> int:
        if n == 0:
            return 0
        n = str(n)
        SUM = sum(int(i) for i in n)
        res = []
        for c in n:
            if c != '0':
                res.append(c)
        return int(''.join(res)) * SUM
