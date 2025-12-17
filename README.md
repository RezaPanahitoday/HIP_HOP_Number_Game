
# HIP HOP Number Game (User Input Version)

## Description

This Python script is an interactive number game that takes a number `n` from the user and iterates from 1 up to `n - 1`.  
Based on divisibility rules, it prints different outputs:

- Prints **"HIP"** for numbers divisible by 3  
- Prints **"HOP"** for numbers divisible by 5  
- Prints **"HIP HOP"** for numbers divisible by both 3 and 5  
- Prints the number itself if none of the conditions are met  

This version demonstrates user input handling and conditional logic in Python.

---

## How It Works

1. The user enters a number `n`.
2. The program loops from `1` to `n - 1`.
3. For each number:
   - If divisible by both 3 and 5 → prints `HIP HOP`
   - If divisible by 5 → prints `HOP`
   - If divisible by 3 → prints `HIP`
   - Otherwise → prints the number

---

## Example Run

Enter your number (1, n): 16
```
1
2
HIP
4
HOP
HIP
7
8
HIP
HOP
11
HIP
13
14
HIP HOP
15

```
---

## Skills Used

- Python fundamentals
- User input handling (`input`, `int`)
- Conditional statements (`if`, `elif`, `else`)
- Looping with `for` and `range`
- Logical operators
- Writing clean and readable code

---

## Usage

1. Clone the repository:

```bash
git clone <your-repo-link>
cd <repo-folder>
