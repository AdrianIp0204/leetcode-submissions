class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        net = set(nums)
        res = max(int(mean(nums)) + 1, 1)
        while res in net:
            res += 1
        return res
