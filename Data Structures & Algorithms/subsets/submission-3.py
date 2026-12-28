class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        answer = []
        n = len(nums)
        current = []
        def backtrack(i):
            if i == n:
                answer.append(current.copy())
                return

            current.append(nums[i])
            backtrack(i + 1)
            current.pop()
            backtrack(i + 1)
        
        backtrack(0)
        return answer
        



