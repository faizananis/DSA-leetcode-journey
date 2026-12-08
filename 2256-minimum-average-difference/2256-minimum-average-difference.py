class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        ans=(-1,float('inf'))
        left_sum=0
        right_sum=sum(nums)
        left_avg=0
        right_avg=0
        n=len(nums)
        for i in range(len(nums)):
            left_sum+=nums[i]
            right_sum-=nums[i]
            left_avg=left_sum//(i+1)
            if n-i-1>0:
                right_avg=int(right_sum/(n-i-1))
            else:
                right_avg=0
            val=abs(left_avg-right_avg)
            if val<ans[1]:
                ans=(i,val)
            print(ans[1])
        return ans[0]
