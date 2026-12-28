class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        answer = []
        n = len(nums)
        current = []
        def backtrack(i):
            if i == n:
                return answer.append(current.copy())

            current.append(nums[i])
            backtrack(i + 1)
            current.pop()
            return backtrack(i + 1)
        
        backtrack(0)
        return answer
        



