# LBCV201D - Rating 577

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Problem (Make Avg) - Solve sub-components

Given the integers $A$ and $C$ - how do we find their average - the integer $B$?
Code this sub-problem in the IDE to continue.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:28:28.838Z  

```c_cpp
// Solution as follows 
#include <bits/stdc++.h>

using namespace std;
int main()
{
    int A = 15;
    int C = 19;
    int B = (A + C) / 2;
    cout << B << endl;

    A = 16;
    C = 18;
    B = (A + C) / 2;
    cout << B << endl;

    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LBCV201D)