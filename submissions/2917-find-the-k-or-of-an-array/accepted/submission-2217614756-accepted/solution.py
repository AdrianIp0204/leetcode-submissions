class Solution:
    def findKOr(self, nums: List[int], k: int) -> int:
        tmp = [0] * k
        for n in nums:
            curr = n
            for i in range(k):
                og = tmp[i]
                tmp[i] |= curr
                curr = (curr^og)^tmp[i]
                if curr == 0:
                    break
        return tmp[-1]
