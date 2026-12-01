class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = defaultdict(list)
        visited = set()

        for crs, pre in prerequisites:
            courses[crs].append(pre)

        def dfs(course):
            if course in visited:
                return False
            if not courses[course]:
                return True

            visited.add(course)
            for c in courses[course]:
                if not dfs(c):
                    return False

            visited.remove(course)
            courses[course] = []
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True