class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        uniset=set()
        l=0
        ans=0                   #optimal
        for r in range(len(s)):
            ch=s[r]
            if ch not in uniset:
                uniset.add(ch)
            else:
                while ch in uniset:
                    uniset.remove(s[l])
                    l+=1
                uniset.add(ch)
            ans=max(ans,r-l+1)
        return ans 
        
        # count=0
        # for i in range(len(s)):
        #     for j in range(i,len(s)):       #time limit Exceeded
        #         temp=""
        #         for m in range(i,j+1):
        #             temp+=s[m]
        #         if len(temp)==len(set(temp)):
        #             count=max(count,len(temp))
        # return count


      