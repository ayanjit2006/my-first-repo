# PPSC98 - Rating 660

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Nested loops continued

Listen

Ok - try out a problem yourself.

### Task

Given an integer $N$ - create a square pattern of side $N$.

Check the sample output given below for $N$ = 4.

### Sample 1:
Input
Output
```
4
```
```
 ** ** 
 ** ** 
 ** ** 
 ** ** 
```

## Solution

**Language:** Python  
**Runtime:** 0.00 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T11:03:25.795Z  

```py
n = int(input())

i=0
while i < n:
    j=0
    while j < n:
        print('* ', end='')
        j = j + 1
    print()
    i = i + 1
```

---

[View on CodeChef](https://www.codechef.com/problems/PPSC98)