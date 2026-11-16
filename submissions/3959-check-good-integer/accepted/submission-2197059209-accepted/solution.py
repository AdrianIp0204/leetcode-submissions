class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        squareSum = digitSum = 0
        while n:
            d = n % 10
            squareSum += d * d
            digitSum += d
            n //= 10
        return squareSum - digitSum >= 50
