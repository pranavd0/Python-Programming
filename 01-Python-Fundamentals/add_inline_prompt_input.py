"""
File Name        : add_inline_prompt_input.py
Description      : Reads two integers using inline prompt strings in input() and prints their sum.
Author           : Pranav Dhawale
Input            : Two integers from standard input
Output           : Sum of the two input integers.
Algorithm        : Pass prompt strings directly to input(), cast to int, sum, and display result.
Time Complexity  : O(1)
Space Complexity : O(1)
"""

iNo1 = int(input("Enter First Number : "))

iNo2 = int(input("Enter Second Number : "))

iAns = iNo1 + iNo2

print("Addition is : ", iAns)
