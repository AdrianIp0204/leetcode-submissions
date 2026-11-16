from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        nap = Counter(bulbs)
        res = []
        for k, v in nap.items():
            if v & 1:
                res.append(k)
        res.sort()
        return res
