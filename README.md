# 🐍 Python Code - Learning and Practice Repository

A comprehensive collection of **Python programming** code, covering fundamentals, data structures, algorithms, problem-solving, and practical applications. This repository is designed for learning Python from beginner to advanced levels with hands-on practice and real-world examples.

## 🎯 Purpose

This repository is designed for:
- **Learning Python fundamentals** from scratch
- **Mastering Python syntax** and best practices
- **Understanding Data Structures** (lists, dictionaries, sets, etc.)
- **Practicing Algorithms** and problem-solving
- **Building strong programming foundations**
- **Interview preparation** for technical interviews
- **Real-world problem solving** with Python

## 🛠️ Technology Stack

- **Language**: Python 3.6+
- **IDE/Editor**: PyCharm, VS Code, Jupyter Notebook, or any text editor
- **Package Manager**: pip
- **Virtual Environment**: venv or conda (optional)

## 📁 Project Structure

```
Python-code/
├── pythoncode.py          # Main Python practice and implementations
├── Qustion.py            # Practice questions and solutions
└── README.md             # This file
```

## 📚 Topics Covered

### Level 1: Fundamentals

**Python Basics:**
- Variables and data types (int, float, string, boolean)
- User input and output
- Operators (arithmetic, comparison, logical)
- String operations and formatting
- Comments and code documentation

### Level 2: Control Flow

**Decision Making & Loops:**
- If, elif, else statements
- For loops and while loops
- Loop control (break, continue, pass)
- Nested loops
- List comprehensions

### Level 3: Data Structures

**Built-in Collections:**
- **Lists** - Ordered, mutable sequences
- **Tuples** - Ordered, immutable sequences
- **Dictionaries** - Key-value pairs
- **Sets** - Unordered, unique elements
- **Strings** - Immutable sequences of characters

**Operations:**
- Indexing and slicing
- Iteration and traversal
- Addition, removal, modification
- Sorting and searching

### Level 4: Functions & Modules

**Function Programming:**
- Function definition and calling
- Parameters and arguments
- Return values
- Default arguments and keyword arguments
- *args and **kwargs
- Lambda functions
- Decorators

**Modules:**
- Importing modules
- Using built-in modules (math, random, datetime, etc.)
- Creating custom modules
- Package management

### Level 5: Object-Oriented Programming

**OOP Concepts:**
- Classes and objects
- Attributes and methods
- Constructors (__init__)
- Instance and class variables
- Inheritance and polymorphism
- Encapsulation and access modifiers
- Special methods (__str__, __repr__, etc.)

### Level 6: Advanced Problem-Solving

**Common Problems:**
- String manipulation and algorithms
- Number problems and mathematical operations
- Searching and sorting
- Pattern matching
- Recursion and backtracking
- Dynamic programming (basic)

### Level 7: Working with Files

**File Operations:**
- Reading files (text and binary)
- Writing to files
- File handling and context managers
- Working with CSV, JSON, and other formats

### Level 8: Libraries & Practical Applications

**Popular Libraries:**
- **NumPy** - Numerical computing
- **Pandas** - Data analysis and manipulation
- **Requests** - HTTP library
- **BeautifulSoup** - Web scraping
- **Matplotlib** - Data visualization

## 🚀 Getting Started

### Prerequisites

- **Python 3.6 or higher** installed on your system
- **pip** (Python package manager)
- Text editor or IDE (VS Code, PyCharm, etc.)
- Command line/Terminal access

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ravisingh-6386/Python-code.git
   cd Python-code
   ```

2. **Verify Python installation:**
   ```bash
   python --version
   # or
   python3 --version
   ```

3. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   
   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

4. **Install dependencies (if any):**
   ```bash
   pip install -r requirements.txt
   ```

### Running Python Programs

#### Using Command Line:

```bash
# Run a Python file
python pythoncode.py

# Run with Python 3 explicitly
python3 pythoncode.py

# Run interactive mode
python
# or
python3
```

#### Using IDE:
- Open the file in your IDE
- Click "Run" button or press Ctrl+Shift+F10 (PyCharm) / Ctrl+Shift+D (VS Code)
- Or right-click and select "Run"

## 📖 Learning Roadmap

### Week 1-2: Python Fundamentals
```
1. Variables and data types
2. Operators and expressions
3. User input/output
4. Comments and documentation
5. Basic string operations
```

### Week 3-4: Control Flow & Loops
```
6. If-elif-else statements
7. For loops
8. While loops
9. Loop control (break, continue)
10. Nested loops and list comprehensions
```

### Week 5-6: Data Structures
```
11. Lists - creation, operations, methods
12. Tuples - immutable sequences
13. Dictionaries - key-value pairs
14. Sets - unique elements
15. String manipulation and methods
```

### Week 7-8: Functions & Organization
```
16. Function definition and calling
17. Parameters and return values
18. Scope and namespaces
19. *args and **kwargs
20. Lambda functions
```

### Week 9-10: Object-Oriented Programming
```
21. Classes and objects
22. Attributes and methods
23. Constructors and initialization
24. Inheritance
25. Polymorphism and special methods
```

### Week 11-12: Advanced Topics
```
26. File handling
27. Exception handling (try-except)
28. Modules and packages
29. Recursion
30. Problem-solving and algorithms
```

### Week 13+: Practical Applications
```
31. Working with external libraries
32. Data analysis with Pandas
33. Web scraping
34. Working with APIs
35. Building small projects
```

## 💻 Code Examples

### Running a Python Script:

```bash
# Simple execution
python pythoncode.py

# Redirect output to file
python pythoncode.py > output.txt

# Run with specific Python version
python3 pythoncode.py
```

### Python Program Structure:

```python
# 1. Imports at the top
import sys
from datetime import datetime

# 2. Constants (UPPER_CASE)
MAX_SIZE = 100
DEBUG = True

# 3. Function definitions
def greet(name):
    """Function docstring explaining what it does"""
    return f"Hello, {name}!"

# 4. Class definitions
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# 5. Main block
if __name__ == "__main__":
    print(greet("Python"))
    person = Person("John", 30)
```

### Common Operations:

```python
# Variables and data types
age = 25
name = "Alice"
is_active = True
balance = 1500.75

# Lists
fruits = ["apple", "banana", "orange"]
fruits.append("grape")

# Dictionaries
student = {"name": "Bob", "age": 20, "grade": "A"}
print(student["name"])

# Loops
for i in range(1, 6):
    print(i)

# Functions
def add(a, b):
    return a + b

result = add(5, 3)
```

## 🔑 Key Python Concepts

### Data Types

| Type | Example | Mutable |
|------|---------|---------|
| int | `42` | N/A |
| float | `3.14` | N/A |
| str | `"hello"` | No |
| list | `[1, 2, 3]` | Yes |
| tuple | `(1, 2, 3)` | No |
| dict | `{"key": "value"}` | Yes |
| set | `{1, 2, 3}` | Yes |
| bool | `True/False` | N/A |

### Control Flow

```python
# If-elif-else
if condition:
    # code
elif another_condition:
    # code
else:
    # code

# For loop
for item in iterable:
    # code

# While loop
while condition:
    # code
    if break_condition:
        break
    if skip_condition:
        continue
```

### Functions

```python
# Basic function
def function_name(param1, param2):
    return param1 + param2

# With default arguments
def greet(name="Guest"):
    return f"Hello, {name}!"

# With *args (variable number of arguments)
def sum_numbers(*args):
    return sum(args)

# With **kwargs (keyword arguments)
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
```

### Object-Oriented Programming

```python
# Class definition
class Dog:
    # Class variable
    species = "Canis familiaris"
    
    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    # Instance method
    def bark(self):
        return f"{self.name} says Woof!"
    
    # Special method
    def __str__(self):
        return f"{self.name} is {self.age} years old"

# Create instance
my_dog = Dog("Buddy", 5)
print(my_dog)  # Uses __str__
print(my_dog.bark())
```

## 📊 Time & Space Complexity Reference

| Operation | Time | Space |
|-----------|------|-------|
| List append | O(1) | O(n) |
| List insert | O(n) | O(n) |
| List remove | O(n) | O(n) |
| List search | O(n) | O(1) |
| Dictionary insert/search | O(1) avg | O(n) |
| Set add/remove/search | O(1) avg | O(n) |
| Tuple creation | O(n) | O(n) |
| String concatenation | O(n) | O(n) |
| Sorting | O(n log n) | O(n) |
| Searching (binary) | O(log n) | O(1) |

## 🐛 Common Errors & Solutions

### Error: ModuleNotFoundError
```python
# Problem: Module not installed
ImportError: No module named 'numpy'

# Solution: Install using pip
pip install numpy
```

### Error: IndentationError
```python
# Problem: Incorrect indentation
if x > 5
print("x is greater than 5")  # Missing colon and indentation

# Solution: Add colon and proper indentation
if x > 5:
    print("x is greater than 5")
```

### Error: TypeError
```python
# Problem: Using wrong data type
result = "5" + 3  # Can't add string and int

# Solution: Convert to same type
result = int("5") + 3
```

### Error: IndexError
```python
# Problem: Accessing index that doesn't exist
my_list = [1, 2, 3]
print(my_list[5])  # IndexError

# Solution: Check list length or use try-except
if len(my_list) > 5:
    print(my_list[5])
```

## 📝 Best Practices

1. **Follow PEP 8** - Python style guide
   ```python
   # Good: Clear variable names
   user_age = 25
   
   # Bad: Unclear abbreviations
   ua = 25
   ```

2. **Use Comments Wisely**
   ```python
   # Good: Explain why, not what
   # User age must be >= 18 for voting
   if user_age >= 18:
       can_vote = True
   
   # Bad: Obvious comments
   # Set can_vote to True
   can_vote = True
   ```

3. **Write Docstrings**
   ```python
   def calculate_area(radius):
       """Calculate the area of a circle given radius.
       
       Args:
           radius (float): The radius of the circle
       
       Returns:
           float: The area of the circle
       """
       return 3.14159 * radius ** 2
   ```

4. **Handle Exceptions Properly**
   ```python
   try:
       result = 10 / int(user_input)
   except ValueError:
       print("Please enter a valid number")
   except ZeroDivisionError:
       print("Cannot divide by zero")
   finally:
       print("Operation completed")
   ```

5. **Use Virtual Environments**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

## 📚 Learning Resources

### Official Documentation
- [Python Official Docs](https://docs.python.org/3/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)

### Books
- "Python Crash Course" - Eric Matthes
- "Automate the Boring Stuff with Python" - Al Sweigart
- "Fluent Python" - Luciano Ramalho

### Online Platforms
- [LeetCode](https://leetcode.com) - Algorithm problems
- [HackerRank](https://www.hackerrank.com) - Coding challenges
- [GeeksforGeeks](https://www.geeksforgeeks.org) - Tutorials
- [Codecademy](https://codecademy.com) - Interactive learning
- [DataCamp](https://datacamp.com) - Data science focus

### YouTube Channels
- Corey Schafer - Python tutorials
- Code with Harry - Hindi/English
- Programming with Mosh - Python basics
- Tech With Tim - Python projects

## 🚀 Future Enhancements

- [ ] More data structure implementations
- [ ] Additional algorithm solutions
- [ ] Web development examples (Flask/Django)
- [ ] Data science projects (NumPy, Pandas)
- [ ] GUI development examples (Tkinter, PyQt)
- [ ] Database integration (SQLite, MySQL)
- [ ] API development tutorials
- [ ] Web scraping examples
- [ ] Machine learning basics
- [ ] Unit testing and debugging

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/NewFeature`)
3. Add your Python implementations
4. Follow PEP 8 style guidelines
5. Add clear comments and docstrings
6. Test your code thoroughly
7. Submit a pull request

### Guidelines
- Write clean, readable code
- Use meaningful variable and function names
- Include docstrings for functions
- Add comments for complex logic
- Update this README if adding new topics

## 📄 License

This project is open source and available to the public.

## 👤 Author

**Ravi Singh** (@ravisingh-6386)

## 📞 Support & Contact

For questions or assistance:
- Open a GitHub issue
- Review code comments for explanations
- Check the Python documentation
- Contact via GitHub profile

## 📊 Repository Statistics

- **Created**: December 10, 2025 (53 days ago)
- **Last Updated**: January 9, 2026
- **Language**: Python 3
- **Total Files**: 2 main practice files
- **Status**: Active Learning

## 🎓 What You'll Learn

After working through this repository, you'll understand:

✅ Python syntax and fundamentals  
✅ Data structures (lists, dictionaries, sets, tuples)  
✅ Control flow (if-else, loops)  
✅ Functions and scope  
✅ Object-Oriented Programming  
✅ File handling and I/O  
✅ Exception handling  
✅ Problem-solving and algorithms  
✅ Using Python libraries  
✅ Best practices and style guidelines  
✅ Preparation for coding interviews  

## 💡 Tips for Success

1. **Practice Regularly** - Code every day, even if just for 15 minutes
2. **Read Others' Code** - Learn from different coding styles
3. **Debug Actively** - Use print statements and debuggers
4. **Start Small** - Master basics before moving to advanced topics
5. **Build Projects** - Apply what you learn in real projects
6. **Join Communities** - Learn from other Python developers
7. **Document Your Code** - Future you will thank present you

## ⭐ Star This Repository!

If you find this helpful, please give it a star ⭐ to show your support!

---

**Happy Learning! 🚀**

*Keep coding, stay curious, and enjoy your Python learning journey!*

---

**Made with ❤️ by Ravi Singh**

[GitHub Repository](https://github.com/ravisingh-6386/Python-code)
