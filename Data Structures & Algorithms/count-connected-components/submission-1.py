class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))

        def find(x):
            if parent[x] != x: # x itseft is not root
                parent[x] = find(parent[x])
            
            return parent[x]
        
        def union(x, y):
            root_x, root_y = find(x), find(y)
            if root_x > root_y:
                parent[root_x] = root_y
                for i in range(n):
                    if parent[i] == root_x:
                        parent[i] = root_y
            else:
                parent[root_y] = root_x
                for i in range(n):
                    if parent[i] == root_y:
                        parent[i] = root_x
        

        for u, v in edges:
            union(u, v)
                
        return len(set(parent))

            
        