from collections import defaultdict
from math import comb
class Solution:
    def similarPairs(self, words: list[str]) -> int:
        res = 0
        nap = defaultdict(int)
        for word in words:
            mask = 0
            for c in word:
                mask |= 1 << (ord(c)-97)
            nap[mask] += 1
        for v in nap.values():
            if v >= 2:
                res += comb(v, 2)
        return res
