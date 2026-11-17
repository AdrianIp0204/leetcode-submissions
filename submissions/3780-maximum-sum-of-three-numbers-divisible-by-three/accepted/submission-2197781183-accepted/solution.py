class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        nap = {
            0:[],
            1:[],
            2:[]
        }
        for n in nums:
            heappush(nap[n%3], n)
            if len(nap[n%3]) > 3:
                heappop(nap[n%3])

        return max(
            sum(nap[0]) if len(nap[0]) == 3 else 0,
            sum(nap[1]) if len(nap[1]) == 3 else 0,
            sum(nap[2]) if len(nap[2]) == 3 else 0,
            max(nap[0]) + max(nap[1]) + max(nap[2]) if nap[0] and nap[1] and nap[2] else 0
        )
