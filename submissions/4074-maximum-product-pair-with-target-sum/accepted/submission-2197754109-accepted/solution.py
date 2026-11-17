class Solution:
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        nap = {n:i for i,n in enumerate(nums)}
        res = (float('-inf'), float('-inf'), float('-inf'))

        for i, n in enumerate(nums):
            t = target-n
            if n > t and t in nap:
                res = max(res, (n * t, i, nap[t]))
        
        return [-1,-1] if res == (float('-inf'), float('-inf'), float('-inf')) else [res[1], res[2]]
