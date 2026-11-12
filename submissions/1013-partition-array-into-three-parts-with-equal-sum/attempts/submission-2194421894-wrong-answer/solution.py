class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        target = sum(arr)
        if target % 3 != 0:
            return False
        target //= 3
        res = curr = 0
        for n in arr:
            curr += n
            if curr == target:
                res += 1
                curr = 0
        return True if res == 3 else False
