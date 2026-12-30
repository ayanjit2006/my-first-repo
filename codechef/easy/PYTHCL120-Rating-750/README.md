# PYTHCL120 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Break Statement

Listen

The **`break`** statement is a control statement in Python that allows you to exit a loop prematurely.

- When the `break` statement is encountered inside a loop, the loop is immediately terminated
- The program execution continues with the next statement after the loop

Example:

```
fruits = ["apple", "banana", "orange", "grape"]

for item in fruits:
    if item == "orange":
        break
    print(item)

```

Output:

```
apple
banana

```

In this example, the FOR loop iterates over each fruit in the `fruits` list. Inside the loop, there is an `if` statement that checks if the current fruit is equal to "orange". When the condition becomes true, the `break` statement is executed, and the loop is immediately terminated.

### Explanation for the above example:
#### To summarise
- The loop will start with "apple", check whether it is equal to "orange", as it is not equal, the loop will continue.
- Then the loop will run for "banana", again it is not equal to "orange", the loop will continue.
- Then the loop will run for "orange" and the condition becomes `True`. In this case `break` is executed and the loop is exited.
- Because the loop exited as soon as `break` was found, the Print(item) will not run for "orange".

### Your Task!

Write a program which does the following

- You are given a list consisting of 12 integers - the number of days in each month in a year
- You need to iterate through the `loop` and print the number of days
- Exit the `loop` if you find any integer which is less than 30, output this integer before breaking the loop

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T11:01:52.229Z  

```py
# Solution as follows

days = [30, 31, 30, 30, 31, 30, 20, 30, 31, 30, 31, 30]

for day in days:
    print(day)
    if day < 30:
        break
```

---

[View on CodeChef](https://www.codechef.com/problems/PYTHCL120)