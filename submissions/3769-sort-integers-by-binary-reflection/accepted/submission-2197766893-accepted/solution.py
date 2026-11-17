class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        nap = {}
        for n in nums:
            tmp = n
            reverse = 0
            while n:
                reverse = (reverse << 1) | (n & 1)
                n >>= 1
            nap[tmp] = reverse
        return list(sorted(nums, key=lambda x: (nap[x], x)))
