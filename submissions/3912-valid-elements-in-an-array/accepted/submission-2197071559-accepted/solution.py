class Solution:
    def findValidElements(self, nums: list[int]) -> list[int]:
        l = len(nums)
        if l <= 2:
            return nums
        res = [nums[0]]
        left = nums[0]
        for i in range(1, l - 1):
            if nums[i] > left:
                res.append(nums[i])
            else:
                for j in range(i + 1, l):
                    if nums[j] >= nums[i]:
                        break
                else:
                    res.append(nums[i])
            left = max(left, nums[i])
        res.append(nums[-1])
        return res
