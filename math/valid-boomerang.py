class Solution(object):
    def isBoomerang(self, points):
        """
        :type points: List[List[int]]
        :rtype: bool
        """
        x_1 = points[0][0]
        y_1 = points[0][1]
        x_2 = points[1][0]
        y_2 = points[1][1]
        x_3 = points[2][0]
        y_3 = points[2][1]
        if (x_1 == x_2 and y_1 == y_2) or (x_1 == x_3 and y_1 == y_3) or (x_2 == x_3 and y_2 == y_3):
            print("1")
            return False
        if (x_1 == x_2 and x_1 == x_3) or (y_1 == y_2 and y_1 == y_3):
            print("2")
            return False
        if (x_1 == x_2 or x_1 == x_3) or (y_1 == y_2 or y_1 == y_3):
            print("3")
            return True
        if (y_2 - y_1)/(1.0*(x_2 - x_1)) == (y_3 - y_1)/(1.0*(x_3 - x_1)):
            print("4")
            return False
        return True
