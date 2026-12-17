"""
File Name        : input_integer_addition.py
Description      : Reads two user inputs, casts them to integers using int(), and prints their arithmetic sum.
Author           : Pranav Dhawale
Input            : Two integers from standard input
Output           : Arithmetic sum of the two integers.
Algorithm        : Read strings via input(), convert with int(), compute sum, and print result.
Time Complexity  : O(1)
Space Complexity : O(1)
"""

print("Enter First Number : ")
No1 = int(input())

print("Enter Second Number : ")
No2 = int(input())

Ans = No1 + No2

print("Addition is : ", Ans)
