class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        n = len(nums)
        res = 0
        for i in range(n):
            curr = nums[i]
            MIN = nums[i]
            res += 1
            for j in range(i+1, n):
                curr &= nums[j]
                MIN = min(MIN, nums[j])
                if curr == MIN:
                    res += 1
        return res
