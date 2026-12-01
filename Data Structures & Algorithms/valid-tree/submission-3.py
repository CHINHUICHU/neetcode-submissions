class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n == 1:
            return True if not edges else False

        graph = defaultdict(set)

        # return True if source can reach dist
        def dfs(source, node, dist):
            if not graph[node]:
                return False
            if node == dist:
                return True
                        
            for neighbor in graph[node]:
                if neighbor != source and dfs(node, neighbor, dist):
                    return True
            
            return False
        
        nodes = set()
        
        for u, v in edges:
            if dfs(u, u, v):
                return False
            graph[u].add(v)
            graph[v].add(u)
        
        connected_set = set()
        
        def check(i):
            if not graph[i]:
                return
            connected_set.add(i)

            for nei in graph[i]:
                if nei not in connected_set:
                    check(nei)
            
            return

        check(edges[0][0])

        return len(graph.keys()) == len(connected_set)
        
        