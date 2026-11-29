class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        n = len(s)
        res = 2
        for i in range(n):
            nap = {s[i]:1}
            length = 1
            for j in range(i+1, n):
                nap[s[j]] = nap.get(s[j], 0) + 1
                if nap[s[j]] == 3:
                    break
                length += 1
            res = max(res, length)
        return res
