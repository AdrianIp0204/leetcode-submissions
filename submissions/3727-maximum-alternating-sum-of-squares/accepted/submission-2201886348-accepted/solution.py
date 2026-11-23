class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        nums = list(map(lambda x: x*x, nums))
        nums.sort(reverse=True)
        n = len(nums)
        if n&1:
            return sum(nums[:n//2 + 1]) - sum(nums[n//2 + 1:])
        return sum(nums[:n//2]) - sum(nums[n//2:])
