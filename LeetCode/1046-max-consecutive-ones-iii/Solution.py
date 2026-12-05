class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        left = 0
        zero_count = 0
        max_len = 0

        for r in range(len(nums)):
            
                if nums[r] == 0:
                    zero_count+=1

                while zero_count >k:

                    if nums[left] == 0:

                        zero_count -=1
                    
                    left +=1

                max_len  = max(max_len,r-left+1)     

         
        return max_len
        