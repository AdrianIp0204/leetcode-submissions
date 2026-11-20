class Solution:
    def maxProduct(self, n: int) -> int:
        return prod(map(int,nlargest(2,str(n))))
