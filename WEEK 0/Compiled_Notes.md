# CS50P – Week 0: Functions, Variables

## 1. Introduction to Python and the First Program

### What is Python?
Python is a high-level, general-purpose programming language known for its readable syntax and versatility.

### Running a Python Program
Python programs are saved with the `.py` extension.

To execute a Python file from the terminal:

```bash
python hello.py
```

On some systems, use:

```bash
python3 hello.py
```

### Functions
A function is a reusable block of code that performs a specific task.

Example:

```python
print("Hello, world!")
```

Here:
- `print()` is a built-in Python function.
- `"Hello, world!"` is the argument passed to it.
- The function displays the text on the screen.

### Side Effects
A side effect is an observable change caused by executing a function, beyond simply returning a value.

Examples:
- Displaying text using `print()`.
- Writing information to a file.
- Modifying external state.

### Bugs
A bug is an error or flaw in a program that causes it to behave incorrectly or unexpectedly.

---

## 2. Functions, Arguments and Strings

### The print() Function

The `print()` function displays output on the screen.

```python
print("Hello")
print("Welcome to Python")
```

### Strings

A string is a sequence of characters enclosed in quotation marks.

```python
"Hello"
'Python'
"123"
```

Even though `"123"` contains digits, it is a string because it is enclosed in quotation marks.

### Arguments

An argument is a value supplied to a function when it is called.

```python
print("Hello")
```

In this example, `"Hello"` is the argument.

### Function Call vs Function Reference

```python
print
```

This refers to the function itself.

```python
print("Hello")
```

This calls the function and executes it.

---

## 3. Variables and User Input

### Variables

A variable is a name that refers to an object or value in a program.

```python
name = "Bhavesh"
```

Here:
- `name` is the variable.
- `"Bhavesh"` is the string value.
- `=` is the assignment operator.

Assignment binds a name to an object.

### User Input

The `input()` function allows a program to receive information from the user.

```python
name = input("What is your name? ")
print(name)
```

The program:
1. Displays the question.
2. Waits for the user to enter something.
3. Stores the entered value in `name`.
4. Displays the value.

**Important:** `input()` returns a string, even when the user enters a number.

### Example

```python
age = input("How old are you? ")
print(age)
```

If the user enters `16`, the value stored in `age` is the string `"16"`, not the integer `16`.

### Assignment

The assignment operator `=` assigns a value or object reference to a variable.

```python
x = 10
y = 20
```

Assignment is different from mathematical equality.

---

## 4. Output Formatting and print() Parameters

### String Concatenation

Concatenation means joining strings together.

```python
first = "Hello"
second = "World"

print(first + second)
```

Output:

```text
HelloWorld
```

To include a space:

```python
print(first + " " + second)
```

### Multiple Arguments

The `print()` function can accept multiple arguments.

```python
print("Hello", "Bhavesh")
```

By default, `print()` separates multiple arguments with a space.

### Parameters vs Arguments

- **Parameter:** A variable listed in a function definition.
- **Argument:** The actual value supplied when calling the function.

### The sep Parameter

The `sep` parameter determines what separates multiple arguments.

```python
print("Hello", "World", sep="-")
```

Output:

```text
Hello-World
```

### The end Parameter

The `end` parameter determines what is printed at the end of the output.

By default, `print()` ends with a newline.

```python
print("Hello", end="")
print("World")
```

Output:

```text
HelloWorld
```

---

## 5. String Methods

A method is a function associated with an object. String methods are accessed using dot notation.

### strip()

Removes whitespace from the beginning and end of a string.

```python
name = "  Bhavesh  "
print(name.strip())
```

### lstrip()

Removes whitespace from the left side.

```python
name = "  Bhavesh"
print(name.lstrip())
```

### rstrip()

Removes whitespace from the right side.

```python
name = "Bhavesh  "
print(name.rstrip())
```

### capitalize()

Capitalizes the first character and converts the remaining characters to lowercase.

```python
name = "bhAVESH"
print(name.capitalize())
```

Output:

```text
Bhavesh
```

### title()

Capitalizes the beginning of each word.

```python
name = "bhavesh raman"
print(name.title())
```

Output:

```text
Bhavesh Raman
```

### lower()

Converts all characters to lowercase.

```python
print("HELLO".lower())
```

### upper()

Converts all characters to uppercase.

```python
print("hello".upper())
```

### Method Chaining

Multiple methods can be used in sequence.

```python
name = "  bhavesh raman  "
name = name.strip().title()

print(name)
```

Output:

```text
Bhavesh Raman
```

### String Immutability

Strings in Python are immutable. This means their contents cannot be changed in place.

String methods return new strings rather than modifying the original string.

```python
name = "bhavesh"
name.upper()

print(name)
```

Output:

```text
bhavesh
```

To store the changed string:

```python
name = name.upper()
```

---

## 6. Numbers and Data Types

Python supports several numerical data types.

### int

An integer is a whole number without a decimal point.

```python
age = 16
```

### float

A float is a number that contains a decimal point.

```python
height = 5.9
```

### Type Conversion (Casting)

Casting means converting a value from one data type to another.

#### int()

Converts a compatible value into an integer.

```python
x = int("10")
print(x)
```

#### float()

Converts a compatible value into a floating-point number.

```python
x = float("10.5")
print(x)
```

#### str()

Converts a value into a string.

```python
x = str(100)
print(x)
```

### Example: Adding Two Numbers

Incorrect approach:

```python
x = input("Enter first number: ")
y = input("Enter second number: ")

print(x + y)
```

If the user enters `2` and `3`, the output is:

```text
23
```

This happens because both inputs are strings, and `+` joins them.

Correct approach:

```python
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print(x + y)
```

Output:

```text
5
```

### type()

The `type()` function tells us the data type of an object.

```python
x = 10
print(type(x))
```

Output:

```text
<class 'int'>
```

---

## 7. Floating-Point Numbers, Rounding and f-Strings

### Arithmetic Operators

| Operator | Operation | Example |
|---|---|---|
| `+` | Addition | `5 + 2` |
| `-` | Subtraction | `5 - 2` |
| `*` | Multiplication | `5 * 2` |
| `/` | Division | `5 / 2` |
| `//` | Floor division | `5 // 2` |
| `%` | Modulus (remainder) | `5 % 2` |
| `**` | Exponentiation | `5 ** 2` |

### Floating-Point Precision

Computers represent floating-point numbers using a finite binary representation. Some decimal values cannot be represented exactly.

For example:

```python
x = 0.1 + 0.2
print(x)
```

The result may be:

```text
0.30000000000000004
```

This is a floating-point representation issue.

### round()

The `round()` function rounds a number to a specified number of decimal places.

```python
x = 3.14159
print(round(x, 2))
```

Output:

```text
3.14
```

Python's `round()` uses a tie-breaking rule known as rounding half to even for exact halfway cases.

### f-Strings

An f-string allows variables and expressions to be inserted directly into a string.

```python
name = "Bhavesh"
age = 16

print(f"My name is {name} and I am {age} years old.")
```

### Formatting Decimal Places

```python
x = 3.14159

print(f"{x:.2f}")
```

Output:

```text
3.14
```

Here:
- `f` indicates an f-string.
- `{x}` inserts the variable.
- `:.2f` formats the number to two digits after the decimal point.

---

## 8. Creating Custom Functions

Python allows programmers to define their own functions using the `def` keyword.

### Function Definition

```python
def greet():
    print("Hello!")
```

### Function Call

```python
greet()
```

Defining a function does not execute its body. The function runs when it is called.

### Functions with Parameters

```python
def greet(name):
    print("Hello,", name)

greet("Bhavesh")
```

Here:
- `name` is a parameter.
- `"Bhavesh"` is an argument.

### Default Parameters

A function parameter can have a default value.

```python
def greet(name="World"):
    print("Hello,", name)

greet()
greet("Bhavesh")
```

Output:

```text
Hello, World
Hello, Bhavesh
```

### Indentation

Python uses indentation to define blocks of code.

```python
def greet():
    print("Hello")
    print("Welcome")
```

Standard Python style uses four spaces for each indentation level.

---

## 9. Scope and Return Values

### Scope

Scope refers to the region of a program where a variable can be accessed.

A variable created inside a function is generally local to that function.

```python
def greet():
    message = "Hello"
    print(message)

greet()
```

The variable `message` is local to `greet()`.

### Return Values

The `return` statement sends a value back from a function to the code that called it.

```python
def square(number):
    return number * number

result = square(5)
print(result)
```

Output:

```text
25
```

### print() vs return

**print():**
- Displays information on the screen.
- Does not provide that displayed value as the function's return value.

**return:**
- Sends a value back to the caller.
- Allows the result to be stored, reused, or passed to another function.

Example:

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

### return Terminates a Function

When Python executes a `return` statement, the function ends immediately.

```python
def example():
    return 10
    print("This will not execute")
```

### Implicit None

If a function does not explicitly return a value, Python returns `None`.

```python
def greet():
    print("Hello")

result = greet()
print(result)
```

Output:

```text
Hello
None
```

### Exponentiation

The `**` operator raises a number to a power.

```python
print(2 ** 3)
```

Output:

```text
8
```

Python also provides `pow()`.

```python
print(pow(2, 3))
```

Output:

```text
8
```

---

## 10. Comments, Pseudocode and Debugging

### Comments

Comments are notes written in code that Python ignores during execution.

```python
# This program greets the user

name = input("Enter your name: ")
print(f"Hello, {name}")
```

Comments help explain the purpose or reasoning behind code.

### Pseudocode

Pseudocode is an informal way of describing the steps of a program before writing actual code.

Example:

```text
1. Ask the user for their name.
2. Store the name.
3. Display a greeting.
```

Pseudocode helps organize logic before implementation.

### Common Python Errors

| Error | Meaning |
|---|---|
| `SyntaxError` | Code violates Python's syntax rules. |
| `NameError` | A name or variable is not defined. |
| `TypeError` | An operation is used with an inappropriate type. |
| `ValueError` | A function receives a value of the correct type but an inappropriate value. |
| `IndentationError` | Code has incorrect indentation. |

Example of a `NameError`:

```python
print(username)
```

If `username` has not been defined, Python raises a `NameError`.

Example of a `ValueError`:

```python
age = int("hello")
```

Python cannot convert `"hello"` into an integer.

---

## 11. Important Concepts to Remember

| Concept | Key Idea |
|---|---|
| Function | Reusable block of code |
| Argument | Value passed to a function |
| Parameter | Variable in a function definition |
| Variable | Name referring to an object |
| Assignment | Binds a name to an object |
| String | Sequence of characters |
| Integer | Whole number |
| Float | Floating-point number |
| Casting | Converting between data types |
| Method | Function associated with an object |
| Scope | Region where a name can be accessed |
| Return | Sends a value back to the caller |
| Side effect | Observable change beyond returning a value |
| Bug | Error or flaw in a program |
| f-string | String formatting with embedded expressions |

---

## 12. Practical Revision Experiments

Try writing these programs independently to strengthen your understanding.

1. **Greeting Program:** Ask the user for their name and display a personalized greeting.
2. **Age Calculator:** Ask for the user's birth year and calculate an approximate age.
3. **Simple Calculator:** Take two numbers and perform addition, subtraction, multiplication and division.
4. **Temperature Converter:** Convert Celsius to Fahrenheit.
5. **Average Calculator:** Take three numbers and calculate their average.
6. **Rectangle Calculator:** Take length and width and calculate area and perimeter.
7. **String Formatter:** Take a full name and display it in title case after removing extra spaces.
8. **Function Practice:** Write a function that accepts a number and returns its square.

Do not simply copy these programs. Try to solve them yourself and test different inputs.

---

## 13. Week 0 Completion Checklist

Before moving to Week 1, make sure you can:

- [ ] Explain what a function is.
- [ ] Use `print()` and `input()`.
- [ ] Understand arguments and parameters.
- [ ] Create and use variables.
- [ ] Explain the difference between strings, integers and floats.
- [ ] Convert between data types.
- [ ] Use string methods.
- [ ] Format output using f-strings.
- [ ] Use arithmetic operators.
- [ ] Define custom functions using `def`.
- [ ] Understand indentation.
- [ ] Explain local scope.
- [ ] Understand the difference between `print()` and `return`.
- [ ] Identify common Python errors.
- [ ] Complete all five official Week 0 problem-set questions independently.

**Learning principle:** Understanding a concept means being able to explain it, implement it without copying, modify it for a new situation, and debug it when something goes wrong.
