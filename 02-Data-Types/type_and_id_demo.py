"""
File Name        : type_and_id_demo.py
Description      : Demonstrates built-in type() and id() functions on integer and floating-point objects.
Author           : Pranav Dhawale
Input            : None
Output           : Runtime types (<class 'int'>, <class 'float'>) and memory object IDs.
Algorithm        : Bind int and float literals to Age and Marks, then print type() and id().
Time Complexity  : O(1)
Space Complexity : O(1)
"""

Age = 20
Marks = 90.78

print(type(Age))
print(type(Marks))

print(id(Age))
print(id(Marks))
