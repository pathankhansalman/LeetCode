class Solution(object):
    def heightChecker(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        sorted_heights = list(sorted(heights))
        return sum([int(heights[i] != sorted_heights[i]) for i in range(len(heights))])
