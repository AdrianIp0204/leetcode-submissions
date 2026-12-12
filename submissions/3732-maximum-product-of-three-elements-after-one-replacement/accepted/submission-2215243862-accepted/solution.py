class Solution:
    def maxProduct(self, nums: List[int]) -> int:        
        pos1 = pos2 = 0
        for n in nums:
            n = abs(n)
            if n > pos1:
                pos1, pos2 = n, pos1
            elif n > pos2:
                pos2 = n
        return pos1 * pos2 * 100000
