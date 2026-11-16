class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for crs, prereq in prerequisites:
            adj[prereq].append(crs)  
            indegree[crs] += 1       

        q = deque()
        for n in range(numCourses):
            if indegree[n] == 0:      
                q.append(n)

        finished = 0
        while q:
            node = q.popleft()
            finished += 1
            for nxt in adj[node]:    
                indegree[nxt] -= 1   
                if indegree[nxt] == 0:
                    q.append(nxt)

        return finished == numCourses
