class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left+right) // 2
            print(left, mid, right)
            if nums[mid] == target:
                return True
            if nums[mid] > nums[right]:
                if target < nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
        return False
