class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for crs, prereq in prerequisites:
            adj[prereq].append(crs)   # prereq unlocks crs
            indegree[crs] += 1        # crs needs one more prerequisite done

        q = deque()
        for n in range(numCourses):
            if indegree[n] == 0:      # courses with no prerequisites — can start immediately
                q.append(n)

        finished = 0
        while q:
            node = q.popleft()
            finished += 1
            for nxt in adj[node]:     # for every course that depends on `node`
                indegree[nxt] -= 1    # one of its prerequisites is now satisfied
                if indegree[nxt] == 0:
                    q.append(nxt)

        return finished == numCourses
