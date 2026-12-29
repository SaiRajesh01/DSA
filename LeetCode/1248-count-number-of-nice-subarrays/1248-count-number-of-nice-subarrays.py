class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def atmostk(arr,k):
            ans=0
            l=0
            temp=0
            for r in range(len (arr)):
                if arr[r]%2==1:
                    temp+=1
                while temp>k:
                    if arr[l]%2==1:
                        temp-=1
                    l+=1
                ans=max(ans,r-l+1)
            return ans
        return atmostk(nums,k)-atmostk(nums,k-1)