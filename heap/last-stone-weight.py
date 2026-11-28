class Solution(object):
    def lastStoneWeight(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        def _arr_helper_(arr):
            if len(arr) == 1:
                return [arr[0]]
            if len(arr) == 2:
                if arr[0] == arr[1]:
                    return []
                return [abs(arr[1] - arr[0])]
            #print(arr[:-2], arr[-2:])
            return arr[:-2] + _arr_helper_(arr[-2:])
        curr = list(sorted(stones))
        while 1:
            curr = _arr_helper_(curr)
            if len(curr) == 0:
                return 0
            elif len(curr) == 1:
                return curr[0]
            curr = list(sorted(curr))
