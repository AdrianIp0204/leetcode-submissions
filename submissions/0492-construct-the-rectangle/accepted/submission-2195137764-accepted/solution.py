class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        for w in range(isqrt(area), 0, -1):
            if area % w == 0:
                return [area//w, w]
