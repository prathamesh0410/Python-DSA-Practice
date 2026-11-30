class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        curr_vow = 0
        vowles = 'aeiou'
        for i in range(k):
            if s[i] in vowles:
                curr_vow +=1

        max_vow = curr_vow        
        

        for i in range (k,len(s)):

            if s[i-k] in vowles:
                curr_vow -=1

            if s[i] in vowles:
                curr_vow +=1

            #curr_vow = curr_vow - s[i-k]+s[i]
            max_vow = max(curr_vow,max_vow)

        return max_vow    





        