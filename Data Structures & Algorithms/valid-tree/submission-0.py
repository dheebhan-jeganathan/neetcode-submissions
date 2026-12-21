from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        freqMap = {curr:[] for curr in range(n)}
        for n1, n2 in edges:
            freqMap[n1].append(n2)
            freqMap[n2].append(n1)

        visited, stack = set(), deque()
        visited.add(0)
        stack.append((0, -1))

        while stack:
            curr, parent = stack.pop()

            for child in freqMap[curr]:
                if child == parent:
                    continue

                if child in visited:
                    return False

                visited.add(child)
                stack.append((child, curr))

        return len(visited) == n