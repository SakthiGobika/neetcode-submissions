class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftproduct=[1]*len(nums)
        res=[1]*len(nums)
        for i in range(1,len(nums)):
            leftproduct[i]=nums[i-1]*leftproduct[i-1]
        rightproduct = [1] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            rightproduct[i] = rightproduct[i + 1] * nums[i + 1]
        for i in range(len(nums)):
            res[i]=leftproduct[i]*rightproduct[i]
        return res