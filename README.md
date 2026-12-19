# Python-Programming

## Overview
A topic-wise collection of standalone Python programs following the 20-module Python curriculum structure. Currently **17 Python scripts** are published across `01-Python-Fundamentals/` and `02-Data-Types/`, with additional curriculum modules added progressively on a daily schedule.

## Repository Structure
```text
Python-Programming/
├── 01-Python-Fundamentals/          (14 scripts)
├── 02-Data-Types/                   (3 scripts)
├── 03-Operators/                    (upcoming)
├── 04-Control-Statements/           (upcoming)
├── 05-Functions/                    (upcoming)
├── 06-Modules/                      (upcoming)
├── 07-Packages/                     (upcoming)
├── 08-Strings/                      (upcoming)
├── 09-Lists/                        (upcoming)
├── 10-Tuples/                       (upcoming)
├── 11-Sets/                         (upcoming)
├── 12-Dictionaries/                 (upcoming)
├── 13-Object-Oriented-Programming/  (upcoming)
├── 14-Exception-Handling/           (upcoming)
├── 15-File-Handling/                (upcoming)
├── 16-Regular-Expressions/          (upcoming)
├── 17-Lambda-Functions/             (upcoming)
├── 18-Functional-Programming/       (upcoming)
├── 19-Multithreading/               (upcoming)
├── 20-Advanced-Python/              (upcoming)
├── .gitignore
└── README.md
```

### Topics Covered
| Module | Scripts | Focus Areas |
| :--- | :---: | :--- |
| `01-Python-Fundamentals/` | 14 | `print()` basics, dynamic variables, hardcoded & interactive addition, `input()` string vs `int()` casting, sequential execution, intentional `IndentationError` demo |
| `02-Data-Types/` | 3 | `type()` and `id()` inspection on `int`/`float`, `list`/`tuple`/`set` runtime types, and `range()` object representation |
| `03-Operators/` – `20-Advanced-Python/` | — | Upcoming daily curriculum modules |

## Highlights
- **PEP 8 `snake_case` Naming**: Every `.py` file uses descriptive `snake_case` naming reflecting its exact behavior.
- **Standardized Module Docstrings**: Each `.py` file opens with a module docstring documenting file name, description, author, inputs, expected output, algorithm, and time/space complexity (plus assumptions where applicable).
- **Intentional Syntax Error Example**: Includes `01-Python-Fundamentals/indentation_error_demo.py` to illustrate Python's strict top-level indentation rules (`IndentationError`).
- **Built-in Type & Identity Inspection**: `02-Data-Types/` covers inspecting types (`type()`), memory identities (`id()`), collection literals (`list`, `tuple`, `set`), and `range` objects.

## Technologies & Prerequisites
- **Python**: Python 3.x (verified with `Python 3.14.10`)
- **Standard Built-ins**: `print()`, `input()`, `type()`, `id()`, `range()`

## Usage

### Clone
```bash
git clone https://github.com/pranavd0/Python-Programming.git
cd Python-Programming
```

### Run Fundamentals Scripts (`01-Python-Fundamentals/`)
```bash
python3 01-Python-Fundamentals/hello_world.py
python3 01-Python-Fundamentals/input_integer_addition.py
```

### Run Data Types Scripts (`02-Data-Types/`)
```bash
python3 02-Data-Types/type_and_id_demo.py
python3 02-Data-Types/sequence_data_types_demo.py
python3 02-Data-Types/range_data_type_demo.py
```

> **Note:** `01-Python-Fundamentals/indentation_error_demo.py` is an intentional negative example demonstrating inconsistent top-level indentation; running it raises `IndentationError: unexpected indent` as designed.

## Sample Outputs

**`01-Python-Fundamentals/hello_world.py`**
```text
Jay Ganesh...
```

**`01-Python-Fundamentals/input_string_concatenation.py`** (input: `10`, `20`)
```text
Enter First Number : 
<class 'str'>
Enter Second Number : 
Addition is :  1020
```

**`02-Data-Types/type_and_id_demo.py`** (object IDs vary per run)
```text
<class 'int'>
<class 'float'>
140424261885488
140424252635696
```

**`02-Data-Types/sequence_data_types_demo.py`**
```text
<class 'list'>
<class 'tuple'>
<class 'set'>
```

**`02-Data-Types/range_data_type_demo.py`**
```text
<class 'range'>
range(0, 10)
```

## Key Concepts Covered
- **Console I/O & Dynamic Variables**: `print()` formatting, dynamic variable binding (`str`, `int`, `float`), distinguishing raw `input()` string concatenation (`"10" + "20" == "1020"`) from `int(input())` arithmetic, and Python indentation rules.
- **Built-in Data Types & Object Identity**: Inspecting runtime types and memory object IDs via `type()` and `id()`, distinguishing `list`, `tuple`, and `set` literals, and examining `range(10)` objects.

## Verification & Notes
- **Syntax & Execution Check (`Python 3.14.10`)**: Out of 17 published `.py` files across `01-Python-Fundamentals/` and `02-Data-Types/`, **16 scripts** parsed via AST and executed cleanly; **1 intentional negative example** (`01-Python-Fundamentals/indentation_error_demo.py`) raised `IndentationError: unexpected indent` as designed.
- **Progressive Daily Updates**: Modules `03-Operators/` through `20-Advanced-Python/` will be committed and documented progressively.

## Author
- **Name**: Pranav Dhawale
- **GitHub**: [pranavd0](https://github.com/pranavd0)
- **Email**: pranavdhawale2609@gmail.com

## Acknowledgements
- Guidance and classroom foundation from **Marvellous Infosystems** (Piyush Khairnar).
