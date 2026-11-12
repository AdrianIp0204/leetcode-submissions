class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                if nums[right] < nums[left]:
                    left = mid + 1
                else:
                    right = mid - 1

            elif nums[mid] > target:
                if nums[left] > nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                return mid    
        return -1
