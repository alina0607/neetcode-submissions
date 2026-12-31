from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #what courses you need to take before taking key
        adj = defaultdict(list)
        
        for a,b in prerequisites:
            adj[a].append(b)

        seen = set()
        path = set()
        #can you finish this course
        def dfs(index) ->  bool:
            if index in path: return False

            if index in seen: return True

            seen.add(index)
            path.add(index)

            for i in adj[index]:
                if not dfs(i): return False

            path.remove(index)
            return True

        result = True
        for i in range(numCourses):
            if i not in seen:
                if not dfs(i): result = False
            
        return result
            
