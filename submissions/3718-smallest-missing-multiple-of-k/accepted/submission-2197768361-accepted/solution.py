class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        net = set(nums)
        res = k
        while res in net:
            res += k
        return res
