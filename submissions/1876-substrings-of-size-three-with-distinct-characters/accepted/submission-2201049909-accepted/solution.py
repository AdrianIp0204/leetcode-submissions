class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        n = len(s)
        if n < 3:
            return 0
        prev1, prev2, prev3 = s[0], s[1], s[2]
        res = 1 if prev1 != prev2 and prev2 != prev3 and prev1 != prev3 else 0
        for i in range(3, n):
            prev1, prev2, prev3 = prev2, prev3, s[i]
            if prev1 != prev2 and prev2 != prev3 and prev1 != prev3:
                res += 1
        return res
