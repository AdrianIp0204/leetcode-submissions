class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        res = 1
        increase = decrease = 1
        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                if decrease != 0:
                    decrease = 0
                    increase = 1
                increase += 1
                res = max(res, increase)
            elif nums[i] < nums[i-1]:
                if increase != 0:
                    increase = 0
                    decrease = 1
                decrease += 1
                res = max(res, decrease)
            else:
                res = max(res, increase, decrease)
                increase = decrease = 0

        return res
