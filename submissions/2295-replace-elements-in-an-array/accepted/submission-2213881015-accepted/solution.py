class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nap = {n:i for i, n in enumerate(nums)}

        for [old, new] in operations:
            nums[nap[old]] = new
            nap[new] = nap[old]
            del nap[old]

        return nums
