class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = defaultdict(list)
        visited = set()

        for crs, pre in prerequisites:
            courses[crs].append(pre)

        def dfs(course):
            if not courses[course]:
                return True

            visited.add(course)
            for c in courses[course]:
                if c in visited or not dfs(c):
                    return False

            visited.remove(course)
            courses[course] = []
            return True

        for i in range(numCourses + 1):
            if not dfs(i):
                return False

        return True