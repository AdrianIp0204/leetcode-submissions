from functools import cmp_to_key
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        tmp = []
        zero = True
        for n in nums:
            if n != 0:
                zero = False
            tmp.append(str(n))
        if zero:
            return '0'
        def key(a, b):
            ab = a+b
            ba = b+a
            return 1 if ab > ba else -1
        tmp.sort(key=cmp_to_key(key), reverse=True)
        return ''.join(tmp)
