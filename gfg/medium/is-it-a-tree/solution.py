class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        if len(edges) != V - 1:
            return False
        parent = list(range(V))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in edges:
            a, b = find(u), find(v)
            if a == b:
                return False
            parent[a] = b
        return True