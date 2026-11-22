class Solution:
    def findDifferentBinaryString(self, nums: list[str]) -> str:
        l = len(nums[0])
        net = {int(n, 2) for n in nums}
        curr = 0
        while curr in net:
            curr += 1
        return f'{curr:0{l}b}'
