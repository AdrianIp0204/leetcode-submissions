class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] <= nums[right]:
                if target > nums[left] and target > nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1

            elif nums[mid] >= nums[left]:
                if target < nums[right] and target < nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
