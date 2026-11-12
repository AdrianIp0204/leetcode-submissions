class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        nap = Counter(nums)
        res = []
        tmp = []
        while nap:
            tmp = []
            for k in nap.copy():
                tmp.append(k)
                nap[k] -= 1
                if nap[k] < 1:
                    del nap[k]
            res.append(tmp)
        return res
