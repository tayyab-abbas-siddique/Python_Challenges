# Challenge 10: Password Checker

**Difficulty:** Intermediate

## 📝 Problem Statement

Develop a simple password-checking program using a Python function.

The function should receive a password as an argument and compare it with a predefined password. Based on the comparison, it should return an appropriate access message.

## 🎯 Requirements

1. Define a function named `check_password()`.
2. Accept a password as a parameter.
3. Compare the entered password with `"python123"`.
4. If both passwords match, return `"Access Granted"`.
5. Otherwise, return `"Access Denied"`.
6. Print the returned message.

## 💡 Example 1 — Correct Password

**Function Call:**
```python
print(check_password("python123"))
```

**Expected Output:**
```text
Access Granted
```

## 💡 Example 2 — Incorrect Password

**Function Call:**
```python
print(check_password("hello123"))
```

**Expected Output:**
```text
Access Denied
```

## 🧠 Concepts Practiced
- Functions
- Parameters
- Return Statements
- Conditional Statements
- String Comparison
- Boolean Logic

