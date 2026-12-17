"""
File Name        : add_user_values_script.py
Description      : Procedural script reading two integer inputs with inline prompts and printing their sum.
Author           : Pranav Dhawale
Input            : Two integers from standard input
Output           : Addition of the two input integers.
Algorithm        : Read iValue1 and iValue2 via int(input()), compute iSum, and print output.
Time Complexity  : O(1)
Space Complexity : O(1)
"""

iValue1 = int(input("Enter The First Number : "))
iValue2 = int(input("Enter The Second Number : "))

iSum = iValue1 + iValue2

print("Addition is :", iSum)
