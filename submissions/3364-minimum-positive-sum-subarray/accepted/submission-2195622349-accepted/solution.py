class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        n = len(nums)
        res = float('inf')
        for i in range(n):
            curr = nums[i]
            c = 1
            if l <= c <= r and curr > 0:
                res = min(res, curr)
            for j in range(i+1, n):
                curr += nums[j]
                c += 1
                if l <= c <= r and curr > 0:
                    res = min(res, curr)
                elif c > r:
                    break
        return -1 if res == float('inf') else res
