class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        y=set()
        for i in range(len(edges)):
            for j in range(2):
                if edges[i][j] in y:
                    return edges[i][j]
                y.add(edges[i][j])
        


        