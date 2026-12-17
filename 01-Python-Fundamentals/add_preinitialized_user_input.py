"""
File Name        : add_preinitialized_user_input.py
Description      : Pre-initializes integer variables to 0, reads two inputs with separate prompts, and prints their sum.
Author           : Pranav Dhawale
Input            : Two integers from standard input
Output           : Sum of the two input integers.
Algorithm        : Pre-declare variables as 0, print prompts, read via int(input()), and print sum.
Time Complexity  : O(1)
Space Complexity : O(1)
"""

iNo1 = 0
iNo2 = 0 
iAns = 0

print("Enter First Number :")
iNo1 = int(input())

print("Enter Second Number :")
iNo2 = int(input())

iAns = iNo1 + iNo2

print("Addition is : ", iAns)
