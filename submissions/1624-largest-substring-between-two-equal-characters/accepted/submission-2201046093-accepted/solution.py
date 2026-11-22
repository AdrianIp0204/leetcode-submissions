class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        res = -1
        wap = {}
        for i, c in enumerate(s):
            if c in wap:
                res = max(res, i - wap[c] - 1)
            else:
                wap[c] = i
        return res
