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
            res += nap[mask]
            nap[mask] += 1
        return res
