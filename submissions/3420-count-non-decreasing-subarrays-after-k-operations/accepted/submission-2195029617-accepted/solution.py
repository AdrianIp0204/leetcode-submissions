from collections import deque
class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        start = deque()
        res, c, r = 0, 0, len(nums) - 1
        for l in range(len(nums)-1, -1, -1):
            x = nums[l]
            while start and nums[start[0]] <= x:
                s = start.popleft()
                end = start[0] if start else r + 1
                c += (x - nums[s]) * (end - s)
            start.appendleft(l)
            while c > k:
                c -= nums[start[-1]] - nums[r]
                if start[-1] == r:
                    start.pop()
                r -= 1
            res += r - l + 1
        return res
