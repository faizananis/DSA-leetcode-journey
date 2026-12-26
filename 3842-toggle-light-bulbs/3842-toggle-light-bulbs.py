class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        arr=[0]*100
        ans=[]
        for i in range(len(bulbs)):
            if arr[bulbs[i]-1]==1:
                arr[bulbs[i]-1]=0
            else:
                arr[bulbs[i]-1]=1
        for i in range(100):
            if arr[i]==1:
                ans.append(i+1)
        return ans