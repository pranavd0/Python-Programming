"""
File Name        : add_separate_prompt_input.py
Description      : Dynamically binds user-entered integers using separate print prompts and prints their sum.
Author           : Pranav Dhawale
Input            : Two integers from standard input
Output           : Sum of the two input integers.
Algorithm        : Display prompt via print(), read integer via int(input()), compute sum, and print.
Time Complexity  : O(1)
Space Complexity : O(1)
"""

print("Enter First Number :")
iNo1 = int(input())

print("Enter Second Number :")
iNo2 = int(input())

iAns = iNo1 + iNo2

print("Addition is : ", iAns)
