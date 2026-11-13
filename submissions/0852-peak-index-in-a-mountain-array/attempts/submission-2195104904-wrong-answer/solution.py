class Solution:
    def peakIndexInMountainArray(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left+right) // 2

            if nums[mid] >= nums[right]:
                right = mid
            else:
                left = mid + 1
        return left
