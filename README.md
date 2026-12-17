# Python-Programming

## Project Overview
This repository contains a structured collection of Python programming fundamentals organized progressively by curriculum topic. It currently covers the introductory modules—Python basics and I/O, built-in data types, arithmetic operators, control statements (`if-elif-else`, `for`, `while`, `range`), user-defined functions, modular imports (`__name__` guards and import styles), and lists—while preserving the complete 20-module curriculum layout as the Python track progresses.

## Features
- **Curriculum-Aligned Directory Structure**: Includes all 20 standard Python modules (`01-Python-Fundamentals` through `20-Advanced-Python`), with active code in the covered topics and `.gitkeep` placeholders in upcoming modules.
- **PEP 8 `snake_case` File Naming**: Every `.py` module and script uses descriptive `snake_case` naming reflecting its exact behavior.
- **Standardized Module Docstrings**: Each `.py` file begins with a module docstring documenting file name, description, author, inputs, expected outputs, algorithm, time/space complexity, and module dependencies or assumptions.
- **Modular Import & `__name__` Demonstrations**: `06-Modules/` compares all four Python import styles (`import`, aliased `import ... as`, selective `from ... import`, and wildcard `from ... import *`) alongside `__name__` behavior in standalone vs. imported modules.
- **Intentional Negative Example**: Includes `01-Python-Fundamentals/indentation_error_demo.py` to illustrate Python's strict whitespace indentation rules (`IndentationError`).

## Technologies Used
- **Language**: Python 3 (`Python 3.14.10` verified)
- **Standard Built-ins**: `print()`, `input()`, `type()`, `id()`, `len()`, `range()`
- **Version Control**: Git & GitHub

## System Architecture
The repository organizes Python topics into progressive learning stages, starting from fundamentals through functions, modules, data structures, OOP, concurrency, and advanced Python:

```mermaid
flowchart LR
    A["01-04: Fundamentals, Types, Operators & Control Flow"] --> B["05-07: Functions, Modules & Packages"]
    B --> C["08-12: Strings, Lists, Tuples, Sets & Dictionaries"]
    C --> D["13-16: OOP, Exceptions, File I/O & Regex"]
    D --> E["17-20: Lambdas, Functional, Multithreading & Advanced"]
```

For multi-file module resolution (`06-Modules/`):

```mermaid
flowchart LR
    M["arithmetic.py (Addition, Subtraction)"] --> C1["module_import_basic.py"]
    M --> C2["module_import_alias.py"]
    M --> C3["module_import_selective.py"]
    M --> C4["module_import_wildcard.py"]
    S["module_name_server.py (__name__ = module_name_server)"] --> MC["module_name_client.py (__name__ = __main__)"]
```

## Project Structure
```text
Python-Programming/
├── 01-Python-Fundamentals/
│   ├── add_hardcoded_integers.py
│   ├── add_inline_prompt_input.py
│   ├── add_preinitialized_user_input.py
│   ├── add_separate_prompt_input.py
│   ├── add_two_floats.py
│   ├── add_two_integers.py
│   ├── add_user_values_script.py
│   ├── hello_world.py
│   ├── indentation_error_demo.py
│   ├── input_integer_addition.py
│   ├── input_string_concatenation.py
│   ├── multi_line_print_demo.py
│   ├── sequence_print_demo.py
│   └── variables_demo.py
├── 02-Data-Types/
│   ├── range_data_type_demo.py
│   ├── sequence_data_types_demo.py
│   └── type_and_id_demo.py
├── 03-Operators/
│   └── division_and_modulo_operators.py
├── 04-Control-Statements/
│   ├── even_odd_if_else.py
│   ├── for_loop_four_times.py
│   ├── for_loop_range_negative_step.py
│   ├── for_loop_range_positive_step.py
│   ├── for_loop_range_start_stop.py
│   ├── for_loop_range_stop.py
│   ├── senior_citizen_if_else.py
│   ├── ticket_price_elif_ladder.py
│   └── while_loop_demo.py
├── 05-Functions/
│   ├── function_with_return_value.py
│   ├── main_function_direct_call.py
│   ├── main_function_entry_guard.py
│   ├── multiple_arithmetic_functions.py
│   ├── multiple_function_calls.py
│   └── simple_function_call.py
├── 06-Modules/
│   ├── arithmetic.py
│   ├── dunder_name_standalone.py
│   ├── module_import_alias.py
│   ├── module_import_basic.py
│   ├── module_import_selective.py
│   ├── module_import_wildcard.py
│   ├── module_name_client.py
│   └── module_name_server.py
├── 07-Packages/
│   └── .gitkeep
├── 08-Strings/
│   └── .gitkeep
├── 09-Lists/
│   ├── heterogeneous_list_demo.py
│   ├── list_creation_and_metadata.py
│   ├── list_for_loop_traversal.py
│   └── list_index_access.py
├── 10-Tuples/
│   └── .gitkeep
├── 11-Sets/
│   └── .gitkeep
├── 12-Dictionaries/
│   └── .gitkeep
├── 13-Object-Oriented-Programming/
│   └── .gitkeep
├── 14-Exception-Handling/
│   └── .gitkeep
├── 15-File-Handling/
│   └── .gitkeep
├── 16-Regular-Expressions/
│   └── .gitkeep
├── 17-Lambda-Functions/
│   └── .gitkeep
├── 18-Functional-Programming/
│   └── .gitkeep
├── 19-Multithreading/
│   └── .gitkeep
├── 20-Advanced-Python/
│   └── .gitkeep
├── .gitignore
└── README.md
```

## Prerequisites
- **Python 3.x** (verified with `Python 3.14.10`)

## Installation
```bash
git clone https://github.com/pranavd0/Python-Programming.git
cd Python-Programming
```

## Execution

### Running Standalone Scripts
```bash
python3 01-Python-Fundamentals/hello_world.py
python3 04-Control-Statements/for_loop_range_negative_step.py
```

### Running Module Import Scripts (`06-Modules/`)
Python automatically adds the executed script's directory to `sys.path`, so sibling imports (`arithmetic` and `module_name_server`) work directly from the repository root or from inside `06-Modules/`:
```bash
python3 06-Modules/module_import_basic.py
python3 06-Modules/module_name_client.py
```

> **Note:** `01-Python-Fundamentals/indentation_error_demo.py` is an intentional negative example demonstrating inconsistent top-level indentation; running it raises `IndentationError: unexpected indent` as designed.

## Sample Input and Output

**`01-Python-Fundamentals/hello_world.py`**
```text
Jay Ganesh...
```

**`01-Python-Fundamentals/input_string_concatenation.py`**
```text
Input: 10, 20
Output:
Enter First Number : 
<class 'str'>
Enter Second Number : 
Addition is :  1020
```

**`01-Python-Fundamentals/input_integer_addition.py`**
```text
Input: 10, 20
Output:
Enter First Number : 
Enter Second Number : 
Addition is :  30
```

**`02-Data-Types/sequence_data_types_demo.py`**
```text
<class 'list'>
<class 'tuple'>
<class 'set'>
```

**`04-Control-Statements/for_loop_range_negative_step.py`**
```text
10
8
6
4
```

**`06-Modules/module_import_basic.py`**
```text
Input: 20, 10
Output:
Enter The First Number : Enter The Second Number : Addition is : 30
Subtraction is : 10
```

**`06-Modules/module_name_client.py`**
```text
Inside Main :  __main__
Iniside Display :  module_name_server
```

**`09-Lists/heterogeneous_list_demo.py`**
```text
[11, 21.89, 'Pune', True]
<class 'list'>
4
```

## Technical Concepts Implemented
- **Fundamentals & Console I/O**: `print()`, dynamic variable binding, integer vs. float arithmetic, default `str` return type of `input()`, explicit `int(input())` type casting, and strict indentation enforcement.
- **Data Types & Inspection**: Inspecting runtime types and object identity with `type()` and `id()`, distinguishing `list`, `tuple`, `set`, and `range` objects.
- **Operators**: Floating-point true division (`/`) vs. integer remainder (`%`).
- **Control Statements**: `if-else`, `if-elif-else` range-based conditional ladders, `while` loops, and `for` loops across 1-, 2-, and 3-argument `range()` forms (including negative step values).
- **Functions**: Defining reusable functions with `def`, multiple calls, parameterized functions with `return` values, `main()` structuring, and `if __name__ == "__main__":` entry-point guards.
- **Modules**: Custom reusable modules (`arithmetic.py`, `module_name_server.py`), basic, aliased (`as`), selective (`from ... import`), and wildcard (`*`) imports, plus `__name__` evaluation (`"__main__"` vs. module name).
- **Lists**: Homogeneous and heterogeneous lists, `len()`, zero-based indexing, and index-based `for` loop traversal.

## Testing
- All 45 `.py` files across the repository were checked on `Python 3.14.10` using AST syntax parsing and direct execution (`python3 -B`):
  - **44 scripts** parsed and executed cleanly with expected outputs (interactive scripts verified with standard input test cases).
  - **1 intentional negative example** (`01-Python-Fundamentals/indentation_error_demo.py`) raised `IndentationError: unexpected indent` as designed.

## Challenges and Learnings
- Distinguishing `input()` string concatenation (`"10" + "20" == "1020"`) from integer arithmetic after `int(input())` conversion.
- Understanding how `range(start, stop, step)` treats `stop` as exclusive and supports reverse counting with negative steps (`range(10, 2, -2)`).
- Seeing how `__name__` resolves to `"__main__"` when executed directly versus `"module_name_server"` when imported by a client module.

## Limitations
- Python coursework has just started, so the following 13 curriculum folders currently contain `.gitkeep` placeholders awaiting upcoming topics:
  - `07-Packages/`, `08-Strings/`, `10-Tuples/`, `11-Sets/`, `12-Dictionaries/`, `13-Object-Oriented-Programming/`, `14-Exception-Handling/`, `15-File-Handling/`, `16-Regular-Expressions/`, `17-Lambda-Functions/`, `18-Functional-Programming/`, `19-Multithreading/`, and `20-Advanced-Python/`.

## Future Enhancements
- Populate `07-Packages/` through `20-Advanced-Python/` with topic-specific scripts as the Python curriculum progresses.
- Add string, tuple, set, and dictionary manipulation exercises (`08-Strings/`, `10-Tuples/`–`12-Dictionaries/`).
- Add OOP, exception handling, file I/O, regex, lambda/functional utilities, and multithreading examples (`13-Object-Oriented-Programming/`–`20-Advanced-Python/`).

## Author
- **Name**: Pranav Dhawale
- **GitHub**: [pranavd0](https://github.com/pranavd0)
- **Email**: pranavdhawale2609@gmail.com

## Acknowledgements
- Guidance and classroom foundation from **Marvellous Infosystems** (Piyush Khairnar).
