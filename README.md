# Python-Programming

## Overview
A topic-wise collection of **45 Python scripts and modules** covering Python fundamentals, built-in data types, operators, control statements (`if-elif-else`, `for`, `while`, `range`), functions, modular imports (`__name__` behavior and import styles), and lists, organized across the 20-module Python curriculum structure.

## Repository Structure
```text
Python-Programming/
├── 01-Python-Fundamentals/
├── 02-Data-Types/
├── 03-Operators/
├── 04-Control-Statements/
├── 05-Functions/
├── 06-Modules/
├── 07-Packages/                    (.gitkeep)
├── 08-Strings/                     (.gitkeep)
├── 09-Lists/
├── 10-Tuples/                      (.gitkeep)
├── 11-Sets/                        (.gitkeep)
├── 12-Dictionaries/                (.gitkeep)
├── 13-Object-Oriented-Programming/ (.gitkeep)
├── 14-Exception-Handling/          (.gitkeep)
├── 15-File-Handling/               (.gitkeep)
├── 16-Regular-Expressions/         (.gitkeep)
├── 17-Lambda-Functions/            (.gitkeep)
├── 18-Functional-Programming/      (.gitkeep)
├── 19-Multithreading/              (.gitkeep)
├── 20-Advanced-Python/             (.gitkeep)
├── .gitignore
└── README.md
```

### Topics Covered
| Module | Scripts | Focus Areas |
| :--- | :---: | :--- |
| `01-Python-Fundamentals/` | 14 | `print()` basics, dynamic variables, hardcoded & interactive addition, `input()` string vs `int()` casting, intentional `IndentationError` demo |
| `02-Data-Types/` | 3 | `type()`, `id()`, `range`, `list`, `tuple`, and `set` inspection |
| `03-Operators/` | 1 | True division (`/`) vs. modulo (`%`) operators |
| `04-Control-Statements/` | 9 | `if-else`, `if-elif-else` ticket-price ladder, `while` loop, 1/2/3-arg `for ... range()` (positive & negative steps) |
| `05-Functions/` | 6 | `def` functions, return values, multiple calls, `main()` structuring, `if __name__ == "__main__":` entry guard |
| `06-Modules/` | 8 | Custom modules (`arithmetic.py`, `module_name_server.py`), 4 import styles (`import`, `as`, `from ... import`, `*`), `__name__` resolution |
| `09-Lists/` | 4 | Homogeneous & heterogeneous lists, `len()`, indexing, and `for` loop traversal |
| `07-Packages/`, `08-Strings/`, `10-Tuples/`–`20-Advanced-Python/` | — | Curriculum placeholders (`.gitkeep`) |

## Highlights
- **PEP 8 `snake_case` Naming**: Every script and module uses descriptive `snake_case` filenames matching its behavior.
- **Standardized Module Docstrings**: Each `.py` file opens with a module docstring documenting file name, description, author, inputs, expected output, algorithm, complexity, and dependencies or assumptions.
- **Import & `__name__` Comparisons**: `06-Modules/` demonstrates all four Python import forms alongside `__name__` behavior when executed directly vs. imported.
- **Intentional Syntax Error Example**: Includes `01-Python-Fundamentals/indentation_error_demo.py` to illustrate Python's strict top-level indentation rules (`IndentationError`).

## Technologies & Prerequisites
- **Python**: Python 3.x (verified with `Python 3.14.10`)
- **Standard Built-ins**: `print()`, `input()`, `type()`, `id()`, `len()`, `range()`

## Usage

### Clone
```bash
git clone https://github.com/pranavd0/Python-Programming.git
cd Python-Programming
```

### Run Any Standalone Script
```bash
python3 01-Python-Fundamentals/hello_world.py
python3 04-Control-Statements/for_loop_range_negative_step.py
```

### Run Module Import Scripts (`06-Modules/`)
Python automatically adds the executed script's directory to `sys.path`, so sibling module imports work directly from the repository root:
```bash
python3 06-Modules/module_import_basic.py
python3 06-Modules/module_name_client.py
```

## Sample Outputs

**`01-Python-Fundamentals/hello_world.py`**
```text
Jay Ganesh...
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

## Key Concepts Covered
- **Console I/O & Typing**: Distinguishing raw `input()` string concatenation (`"10" + "20" == "1020"`) from `int(input())` arithmetic, plus inspecting types and object IDs with `type()` and `id()`.
- **Control Flow**: Range-based `if-elif-else` ladders, `while` iteration, and exclusive-stop `range(start, stop, step)` sequences including negative decrements.
- **Modularity**: Reusable functions, `__main__` execution guards, and module namespace imports (`import`, `as`, `from ... import`, `*`).
- **Lists**: Zero-based indexing, `len()`, heterogeneous values, and loop traversal.

## Verification & Notes
- **Syntax Check (`Python 3.14.10`)**: Out of 45 `.py` files, **44 scripts** parsed cleanly via AST verification; **1 intentional negative example** (`01-Python-Fundamentals/indentation_error_demo.py`) raised `IndentationError: unexpected indent` as designed.
- **Placeholders**: 13 upcoming curriculum folders (`07-Packages/`, `08-Strings/`, and `10-Tuples/` through `20-Advanced-Python/`) contain `.gitkeep` placeholders awaiting future coursework.

## Author
- **Name**: Pranav Dhawale
- **GitHub**: [pranavd0](https://github.com/pranavd0)
- **Email**: pranavdhawale2609@gmail.com

## Acknowledgements
- Guidance and classroom foundation from **Marvellous Infosystems** (Piyush Khairnar).
