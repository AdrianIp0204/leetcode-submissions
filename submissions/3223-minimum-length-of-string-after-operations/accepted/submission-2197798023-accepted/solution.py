class Solution:
    def minimumLength(self, s: str) -> int:
        wap = Counter(s)
        res = 0
        for n in wap.values():
            if n <= 2:
                res += n
            elif n&1:
                res += 1
            else:
                res += 2

        return res
