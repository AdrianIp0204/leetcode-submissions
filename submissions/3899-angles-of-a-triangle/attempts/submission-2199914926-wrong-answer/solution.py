class Solution:
    def internalAngles(self, sides: list[int]) -> list[float]:
        a, b, c = sides
        if a+b<=c or a+c<=b or b+c<=a:
            return []
        x = acos((-c*c + a*a + b*b)/(2*a*b))
        y = asin(b * sin(x)/c)
        x *= 180/pi
        y *= 180/pi
        return list(sorted([x, y, 180-x-y]))
