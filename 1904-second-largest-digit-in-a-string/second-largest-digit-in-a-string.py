class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        dig = set()
        for i in s:
            if i.isdigit():
                dig.add(int(i))
        if len(dig) <= 1:
            return -1
        dig = list(sorted(dig))
        return dig[-2]
        