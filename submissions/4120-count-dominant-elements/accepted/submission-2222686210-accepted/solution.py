class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if (n:= len(nums)) == 1:
            return 1
        res = 0
        for i in range(1, n-1):
            if nums[i] >= (nums[i-1] + nums[i+1]) / 2:
                res += 1
        res += 1 if nums[0] >= nums[1] else 0
        res += 1 if nums[n-1] >= nums[n-2] else 0
        return res
