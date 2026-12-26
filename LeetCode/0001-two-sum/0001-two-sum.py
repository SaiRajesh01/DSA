class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):   #brute force
        #         if nums[i]+nums[j]==target:
        #             return [i,j]

        d1={}                           #optimal
        for i,num in enumerate(nums):
            sec_val=target-num 
            if sec_val in d1:
                return [d1[sec_val],i]
            d1[num]=i
        return []        
        
        