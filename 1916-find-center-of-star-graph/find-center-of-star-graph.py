class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        z=edges[0]
        y=edges[1]
        for i in z:
            if i in y:
                return i