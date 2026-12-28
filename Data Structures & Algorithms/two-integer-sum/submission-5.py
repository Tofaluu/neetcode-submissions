class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_hash = {}

        for i in range(len(nums)):
            num = nums[i]
            complement = target - num

            if complement in nums_hash:
                return [nums_hash[complement], i]
            
            nums_hash[num] = i
        
        return []
