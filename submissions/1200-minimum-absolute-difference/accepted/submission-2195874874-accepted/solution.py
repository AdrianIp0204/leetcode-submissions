class Solution:
    def minimumAbsDifference(self, nums: list[int]) -> list[list[int]]:
        nap = defaultdict(list)
        nums.sort()
        MIN = float('inf')
        for i in range(1, len(nums)):
            diff = nums[i] - nums[i-1]
            MIN = min(MIN, diff)
            if diff == MIN:
                nap[diff].append([nums[i-1], nums[i]])
        return nap[MIN]
