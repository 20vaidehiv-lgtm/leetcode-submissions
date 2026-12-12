class Solution:
    def alternateDigitSum(self, n):
        plus = True
        res = 0

        for digit in map(int, str(n)):
            if plus:
                res = res + digit
            else:
                res = res - digit
            plus = not plus

        return res