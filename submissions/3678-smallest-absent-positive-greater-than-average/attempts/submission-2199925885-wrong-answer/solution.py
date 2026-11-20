class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        net = set(nums)
        res = int(mean(nums)) + 1
        while res in net:
            res += 1
        return res
