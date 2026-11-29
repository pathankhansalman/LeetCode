class Solution(object):
    def findOcurrences(self, text, first, second):
        """
        :type text: str
        :type first: str
        :type second: str
        :rtype: List[str]
        """
        list_str = text.split(" ")
        if len(list_str) < 3:
            return []
        retval = []
        for i in range(len(list_str) - 2):
            if list_str[i] == first and list_str[i + 1] == second:
                retval.append(list_str[i + 2])
        return retval
