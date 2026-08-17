"""

Extracting digit : 
- n % 10 -> gives remainder of last digit
- n // 10 -> gives starting digit except last digit.
 
"""

"""
example:

n = 5873
"""

num = n
while num > 0:
  last_digit = num % 10
  print(last_digit)
  num = num // 10 



""" Question : Count digits """

# Apporach 1

num = n
cnt = 0
while num > 0:
  cnt += 1
  num = num // 10
return cnt

# TC -> O(log 10 (N))  -> because it is keeps on dividing by 10
# SC -> O(1)

# Approach 2

from math import *
def cnt_digits(num):
  return int(log10(num)+1)


""" Question : Check Palindrome """

num = n
result = 0
while num >0 :
  large-digit = num % 10
  result = (result * 10 ) + last-digit
  num = num // 10
return n == num

# TC -> O(log 10(N))  -> keeps on dividing by 10
# SC -> O(1)





""" Question : Armstrong number """
num = n
number-of-digit = len(str(n))
total = 0
while num > 0:
  last-digit = num % 10
  total = total + (last-digit ** number-of-digit)
  num = num // 10
return total == n


# TC -> O(log 10(N))
# SC -> O(1)









