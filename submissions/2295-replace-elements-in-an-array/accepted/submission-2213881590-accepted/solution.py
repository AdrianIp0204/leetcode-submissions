class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nap = {n:i for i, n in enumerate(nums)}

        for [old, new] in operations:
            nap[new] = nap[old]
            nums[nap[old]] = new

        return nums
