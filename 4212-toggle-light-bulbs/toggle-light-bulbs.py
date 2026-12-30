class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        s=set()
        for i in bulbs:
            if i in s:
                s.remove(i)
            else:
                s.add(i)
        return sorted(s)