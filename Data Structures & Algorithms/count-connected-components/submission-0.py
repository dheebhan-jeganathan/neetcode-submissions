class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
		    # create adjacency map based on input edges
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

				# visited starts as False for all 'n' values
        visited = [False] * n
        
        # dfs helper only takes one arg (curr node)
        def dfs(node):
		        # from curr node, iterate over all neighbors
            for nei in adj[node]:
			          # if neighbor hasn't been visited, make it visited
			          # and continue dfs traversal through it
                if not visited[nei]:
                    visited[nei] = True
                    dfs(nei)

				# res value holds # of individual connected components
        res = 0
        # iterate over each node in graph
        for node in range(n):
		        # if that node hasn't been visited, traverse its entire section,
		        # and update res by 1
            if not visited[node]:
                visited[node] = True
                dfs(node)
                res += 1
                
        # by the time overarching loop has finished, dfs has run iterations for
        # each component, reflected by count of res, therefore res can be
        # safely returned
        return res