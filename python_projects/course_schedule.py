class Solution:
    def canFinish(self, numCourses: int, prequisites: list[list[int]]) -> bool:
        graph = {i : [] for i in range(numCourses)}
        
        for a, b in prequisites:
            graph[b].append(a)
            
        visited = set()
        path = set()
        
        def dfs(course):
            if course in path:
                return False 
            
            if course in visited:
                return True
            
            path.add(course)
            
            for neighbor in graph[course]:
                if not dfs(neighbor):
                    return False
                
            path.remove(course)
            visited.add(course)
            
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
            
        return True
