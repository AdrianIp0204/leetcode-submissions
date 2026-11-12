class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        left, right = 0, len(nums) - 1
        n = len(nums)
        if nums[left] == target or nums[right] == target:
            return True
        while left + 1 < n and nums[left] == nums[left+1]:
            left += 1
        while right - 1 >= 0 and nums[right] == nums[right-1]:
            right -= 1
        while left <= right:
            mid = (left+right) // 2
            if nums[mid] == target:
                return True
            if nums[mid] > nums[right]:
                if target < nums[mid]:
                    left = mid + 1
                    while left + 1 < n and nums[left] == nums[left+1]:
                        left += 1
                    while right - 1 >= 0 and nums[right] == nums[right-1]:
                        right -= 1
                else:
                    right = mid - 1
                    while left + 1 < n and nums[left] == nums[left+1]:
                        left += 1
                    while right - 1 >= 0 and nums[right] == nums[right-1]:
                        right -= 1
            else:
                if target < nums[mid]:
                    right = mid - 1
                    while left + 1 < n and nums[left] == nums[left+1]:
                        left += 1
                    while right - 1 >= 0 and nums[right] == nums[right-1]:
                        right -= 1
                else:
                    left = mid + 1
                    while left + 1 < n and nums[left] == nums[left+1]:
                        left += 1
                    while right - 1 >= 0 and nums[right] == nums[right-1]:
                        right -= 1
        return False
