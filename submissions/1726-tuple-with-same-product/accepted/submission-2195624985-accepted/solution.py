class Solution:
    def tupleSameProduct(self, nums: list[int]) -> int:
        nap = defaultdict(int)
        n = len(nums)
        res = 0
        for i in range(n):
            for j in range(i + 1, n):
                p = nums[i]*nums[j]
                res += 8 * nap[p]
                nap[p] += 1
        return res
