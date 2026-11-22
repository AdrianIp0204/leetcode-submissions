class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        res = -1
        n = len(s)
        for i in range(n):
            for j in range(i + 1, n):
                if s[j] == s[i]:
                    res = max(res, j - i - 1)
        return res
