from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        result = []
        adj = defaultdict(list)

        #must take b(value) before a(key)
        for a,b in prerequisites:
            adj[a].append(b)
        
        seen = set()
        path = set()

        #can this course be finish? (without loop)
        def dfs(index) -> bool:

            #how will pre not pass? my pre is my parrent or grandpa
            if index in path: return False
            if index in seen: return True

            path.add(index)
            seen.add(index)

            for pre in adj[index]:
                #if your pre can't finish, you can't finish too
                if not dfs(pre): return False
            
            #your pre all pass, you can finish too
            result.append(index)
            path.remove(index)
            return True

        for i in range(numCourses):
            if i not in seen: 
                if not dfs(i): return []
        
        return result