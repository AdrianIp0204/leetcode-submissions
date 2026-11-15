class Solution:
    def numOfSubarrays(self, nums: list[int]) -> int:
        odd = sum(n&1 for n in accumulate(nums))
        return odd * (len(nums) - odd + 1) % 1000000007
