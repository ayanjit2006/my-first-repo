# PPSC96 - Rating 520

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Power of a Number

Listen

You are given 2 space separated integers $N$ and $m$.

You need to output the value $N^m$. Check the sample output given below.

### Sample 1:
Input
Output
```
5 3
```
```
125
```
### Sample 2:
Input
Output
```
8 4
```
```
4096
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T11:00:38.923Z  

```py
N, M = map(int, input().split())

# Solution as follows
result = 1

# Calculate N to the power M
for i in range(M):
    result = N * result

print(result)

```

---

[View on CodeChef](https://www.codechef.com/problems/PPSC96)