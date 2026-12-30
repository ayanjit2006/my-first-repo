# PPSC94 - Rating 460

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Sum of Even Integers

Listen

You are given an integer $N$.

You need to output the sum of all even integers from 1 to $N$. Check the sample output given below.

### Sample 1:
Input
Output
```
5
```
```
6
```
### Sample 2:
Input
Output
```
10
```
```
30
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T10:59:50.022Z  

```py
# Solution as follows
N = int(input())
sum = 0

for i in range(1, N + 1):
    if i % 2 == 0:
        sum = sum + i

print(sum)

```

---

[View on CodeChef](https://www.codechef.com/problems/PPSC94)