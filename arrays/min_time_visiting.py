class Solution(object):
    def minTimeToVisitAllPoints(self, points):
        total_time = 0

        for i in range(len(points)- 1):
            x1, y1 = points[i]
            x2, y2 = points[i+1]

            x_diff = abs(x2-x1)
            y_diff = abs(y2-y1)

            total_time += max(x_diff, y_diff)

        return total_time