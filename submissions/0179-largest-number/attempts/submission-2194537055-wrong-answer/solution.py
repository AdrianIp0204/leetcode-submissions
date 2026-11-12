from functools import cmp_to_key
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        nums = [str(n) for n in nums]
        def key(a, b):
            ab = a+b
            ba = b+a
            return 1 if ab > ba else -1
        nums.sort(key=cmp_to_key(key), reverse=True)
        return ''.join(nums)
