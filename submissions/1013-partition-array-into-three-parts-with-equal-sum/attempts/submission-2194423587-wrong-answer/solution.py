class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        target = sum(arr)
        if target % 3 != 0:
            return False
        target //= 3
        res = curr = 0
        zero = True
        for n in arr:
            if zero and n != 0:
                zero = False
            curr += n
            if curr == target:
                res += 1
                curr = 0
        return True if res == 3 or zero else False
