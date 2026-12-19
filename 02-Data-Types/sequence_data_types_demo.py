"""
File Name        : sequence_data_types_demo.py
Description      : Demonstrates Python collection literals (list, tuple, set) and prints their runtime types.
Author           : Pranav Dhawale
Input            : None
Output           : <class 'list'>, <class 'tuple'>, and <class 'set'>.
Algorithm        : Initialize a list, tuple, and set, then inspect each with type().
Time Complexity  : O(1)
Space Complexity : O(1)
"""

A = [10, 20, 30]        # List
B = (10, 20, 30.0)      # Tuple
C = {10, 20, 30}        # Set

print(type(A))
print(type(B))
print(type(C))
