class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        nap = {}
        for i, n in zip(chars, limits):
            nap[i] = n
        res = 0
        for c in word:
            if c in nap and nap[c] > 0:
                nap[c] -= 1
                res += 1
        return res
