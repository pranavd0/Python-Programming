"""
File Name        : indentation_error_demo.py
Description      : Educational negative example demonstrating Python's IndentationError on unexpected leading spaces.
Author           : Pranav Dhawale
Input            : None
Output           : IndentationError: unexpected indent at the second print() statement.
Algorithm        : Place mismatched indentation levels on top-level print() statements.
Time Complexity  : O(1)
Space Complexity : O(1)
Assumptions      : Intentionally fails Python compilation/parsing to illustrate indentation rules.
"""

#code generates error due to Indentation

print("India Is My Country")        # 0
    print("Python is Programming Language")     # 1
        print("Pune Maharashtra")       # 2
