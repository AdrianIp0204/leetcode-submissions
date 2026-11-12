class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        heapify(nums)
        add = 0
        for _ in range(k):
            curr = -heappop(nums)
            if curr == 0:
                break
            add += curr
        return sum(nums) + add
