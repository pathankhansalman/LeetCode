from math import gcd

class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        min_len = min(len(str1), len(str2))
        if str1[:min_len] != str2[:min_len]:
            return ""
        len_gcd = gcd(len(str1), len(str2))
        mult1 = int(len(str1)/len_gcd)
        mult2 = int(len(str2)/len_gcd)
        comp_str = ""
        for i in range(mult1):
            comp_str += str1[:len_gcd]
        if comp_str != str1:
            return ""
        comp_str = ""
        for i in range(mult2):
            comp_str += str2[:len_gcd]
        if comp_str != str2:
            return ""
        return str1[:len_gcd]
