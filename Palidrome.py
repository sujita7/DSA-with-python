x = int(input("Enter a number "))
original = x
new_x = 0
if x<0:
    print(False)
else:
    while x>0:
        last_digit = x%10
        new_x = new_x*10 + last_digit
        x = x//10
    if original == new_x:
        print(True)
    else:
        print(False)



# used logic of extraction of digits:
      # x = 121
# last_digit = x%10 -> it gives the last digit 121 -> 1
# new_x = new_x*10 + last_digit -> 0*10 + 1 = 1
# x = x//10 -> gives remaining number -> 12
# 1st iteration -> 121%10 -> 1 , new_x = 1, x = 12
# 2nd itertaion -> 12%10 -> 2 , new_x = 1*10 + 2 = 12, x = 1
# 3rd Iteration -> 1%10 -> 1 , new_x = 12*10 + 1 = 121, x = 0
# 4th Iteration -> out of the loop 
