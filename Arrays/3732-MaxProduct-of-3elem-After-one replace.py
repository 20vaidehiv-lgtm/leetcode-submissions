class Solution:
    def maxProduct(self, nums):
        nums.sort()

        a = nums[0]
        b = nums[1]
        c = nums[-2]
        d = nums[-1]

        x = 100000

        option1 = a * b * x
        option2 = c * d * x
        option3 = a * d * -x

        best = option1
        if option2 > best:
            best = option2
        if option3 > best:
            best = option3

        return best
        