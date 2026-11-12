class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left+right) // 2
            if nums[mid] == target:
                return True

            if nums[mid] == nums[right]:
                right -= 1
                continue
            
            if nums[mid] == nums[left]:
                left += 1
                continue
                    
            if (nums[mid] > nums[right] and nums[left] <= target < nums[mid]) or (nums[mid] <= nums[right] and (target > nums[right] or target <= nums[mid])):
                right = mid - 1
            else:
                left = mid + 1
        return False
