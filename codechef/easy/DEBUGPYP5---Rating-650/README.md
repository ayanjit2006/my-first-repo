# DEBUGPYP5 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T02:38:31.037Z  

```py
# your code goes here
a, b, c, d = map(int, input().split())
p = a - c # price of tv1 after discount was calculated wrong
q = b - d # price of tv2 after discount was calculated wrong
if p < q:
    print("First")
elif p > q:
    print("Second")
else:
    print("Any")

```

---

[View on CodeChef](https://www.codechef.com/problems/DEBUGPYP5)