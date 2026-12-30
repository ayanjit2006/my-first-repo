# PYTH107

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Continue Statement

Listen

Recall that `break` exits the loop entirely when its condition is met - ignoring all subsequent iterations.

The continue statement skips one iteration (in the loop), if a specified condition occurs, and continues with the next iteration in the loop. Let's dive deeper into the continue statement.

### Example

Refer this example code to print odd numbers using continue statement inside the loop.

```
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for number in numbers:
    if number % 2 == 0:
        continue
    print(number)

```

Output:

```
1
3
5
7
9

```

### Task

Write a program that does the following

- Declare a variable $n$ and set it to a user defined input
- Output to the console a series of numbers from 1 to 10 with the following condition
- Skips the number inserted by the user.
### Sample 1:
Input
Output
```
5
```
```
1
2
3
4
6
7
8
9
10
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T11:02:18.686Z  

```py
# Solution as follows

n = int(input())

for i in range(1, 11):
    if i == n:
        continue
    print(i)
```

---

[View on CodeChef](https://www.codechef.com/problems/PYTH107)