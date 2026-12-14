from collections import defaultdict
class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        nap = defaultdict(int)
        for n in arr:
            nap[n%k] += 1
        if nap[0] % 2 != 0:
            return False
        for i, v in nap.items():
            if i != 0 and v != nap[k-i]:
                return False
        return True
