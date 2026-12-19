# Given a number N. Find if the digit sum(or sum of digits) of N is a palindrome number or not.

# Note: A palindrome number is a number which stays the same when reversed. Example- 121, 131, 7 etc.

# INPUT
# N=56
# OUTPUT
# 1
# Explanation
# The digit sum of 56 is 5+6=11

# Since, 11 is a palindrome number. Thus.
# answer is 1.

def palindrome(num):
    # Convert the number to string to check for palindrome
    str_num = str(num)
    return str_num == str_num[::-1]

def digit_sum_palindrome(N):
    digit_sum = sum(int(digit) for digit in str(N))
    return 1 if palindrome(digit_sum) else 0


# Example usage
N = 56
result = digit_sum_palindrome(N)
print(result)  # Output: 1

