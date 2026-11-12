class Solution:
    def largestTriangleArea(self, points: list[list[int]]) -> float:
        n = len(points)
        res = 0
        for i in range(n):
            for j in range(i+1, n):
                a = sqrt((points[i][0] - points[j][0])**2 + (points[i][1] - points[j][1])**2)
                for k in range(j+1, n):
                    b = sqrt((points[i][0] - points[k][0])**2 + (points[i][1] - points[k][1])**2)
                    c = sqrt((points[j][0] - points[k][0])**2 + (points[j][1] - points[k][1])**2)
                    s = (a+b+c) / 2
                    res = max(res, sqrt(s*(s-a)*(s-b)*(s-c)))

        return res
