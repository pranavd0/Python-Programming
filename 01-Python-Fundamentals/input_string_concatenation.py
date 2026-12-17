"""
File Name        : input_string_concatenation.py
Description      : Demonstrates that input() returns a str by default, resulting in string concatenation with +.
Author           : Pranav Dhawale
Input            : Two values entered via standard input
Output           : Prints <class 'str'> for the first input followed by concatenated result.
Algorithm        : Read two values with input(), inspect type(No1), and concatenate using +.
Time Complexity  : O(n) where n is total input string length
Space Complexity : O(n)
"""

print("Enter First Number : ")
No1 = input()

print(type(No1))

print("Enter Second Number : ")
No2 = input()

Ans = No1 + No2

print("Addition is : ", Ans)
