class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        cur = []
        n = len(nums)
        paths = []
        def dfs(i):
            if i == n:
                paths.append(cur.copy())
            else:
                cur.append(nums[i])
                dfs(i + 1)
                cur.pop()
                dfs(i + 1)
        dfs(0)
        return paths


