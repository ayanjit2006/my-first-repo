# PPSC97

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Nested loops

Listen

We learned about `For and While` loops.

Let's discuss `Nested` loops.

Nested loops are a powerful programming construct where one loop is placed inside another loop.

Let us understand this through an example - by printing a `Right Triangle`. Suppose you want to print a right triangle of height `n`, where `n` is the number of rows.

Review the code in the IDE and click on 'Submit' to see the result.

In this example:

- The outer loop controls the number of rows.
- The inner loop controls the number of stars printed in each row, forming the right triangle pattern.
### Sample 1:
Input
Output
```
4
```
```
*
 ** 
 ** *
 ** ** 
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T11:03:05.241Z  

```py
n = int(input())

i = 1
while i<=n:
    j = 1
    while j<=i:
        print("*", end=' ')
        j = j+1
    print()
    i = i+1
```

---

[View on CodeChef](https://www.codechef.com/problems/PPSC97)