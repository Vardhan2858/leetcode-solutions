class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        s = {}
        c=0
        for i in arr:
            if i in s:
                s[i] += 1
            else:
                s[i] = 1
        for i in arr:
            if s[i] == 1:
                c+=1
            if c==k:
                return i
        return ""

        