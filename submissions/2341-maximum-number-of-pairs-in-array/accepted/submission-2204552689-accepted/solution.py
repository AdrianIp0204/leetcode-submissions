from collections import Counter
class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        nap = Counter(nums)
        res1 = res2 = 0
        for v in nap.values():
            d, r = divmod(v, 2)
            res1 += d
            res2 += r
        return [res1, res2]
