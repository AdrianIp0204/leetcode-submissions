class Solution:
    def internalAngles(self, sides: list[int]) -> list[float]:
        a, b, c = sides
        if a+b<=c or a+c<=b or b+c<=a:
            return []
        x, y = acos((-c*c + a*a + b*b)/(2*a*b)) * 180/pi, acos((-b*b + a*a + c*c) / (2*a*c)) *180/pi
        return list(sorted([x, y, 180-x-y]))
