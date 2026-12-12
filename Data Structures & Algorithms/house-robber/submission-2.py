class Solution:
    def rob(self, nums: List[int]) -> int:
        h1 = 0
        h2 = 0
        #we need to check every single house in the array
        for num in nums:
            #pick the max valued house
            temp = max(num + h1, h2)
            #update values for our memoized check
            h1 = h2
            h2 = temp
        return h2