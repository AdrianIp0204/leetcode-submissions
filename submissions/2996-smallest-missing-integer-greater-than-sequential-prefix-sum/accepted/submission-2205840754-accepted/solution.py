class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        curr = nums[0]
        for i in range(1, len(nums)):
            if nums[i] != nums[i-1] + 1:
                break
            curr += nums[i]
        net = set(nums)
        while curr in net:
            curr += 1
        return curr
