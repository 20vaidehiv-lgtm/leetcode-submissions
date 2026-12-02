class Solution(object):
    def divide(self, dividend, divisor):
        INT_MAX = 2147483647
        INT_MIN = -2147483648

    
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
        negative_result = False
        if (dividend < 0) != (divisor < 0):
            negative_result = True

        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

    
        while dividend >= divisor:
            temp_divisor = divisor
            multiple = 1

            while dividend >= (temp_divisor << 1):
                temp_divisor = temp_divisor << 1
                multiple = multiple << 1

            dividend = dividend - temp_divisor
            quotient = quotient + multiple

        if negative_result:
            quotient = -quotient

        return quotient
        