from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        tmp = list(Counter(s).values())
        tmp.sort()
        if len(tmp) <= k:
            return 0
        return sum(tmp[:len(tmp)-k])
