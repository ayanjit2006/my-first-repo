# LBCV201E - Rating 577

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Problem (Make Avg) - Solve sub-components

How do we check the following?

- Are both $A$ and $C$ odd?
- Are both $A$ and $C$ even?
- Is $A$ odd and $C$ even or vice versa?

Code this sub-problem in the IDE to continue.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:29:30.692Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;
int main()
{
    int A = 15;
    int C = 17;
    if (A % 2 == 0 && C % 2 == 0)
    {
        cout << "Both A and C are even" << endl;
    }
    else if (A % 2 != 0 and C % 2 != 0)
    {
        cout << "Both A and C are odd" << endl;
    }
    else
    {
        cout << "A is odd and C is even or vice versa" << endl;
    }
    A = 15;
    C = 18;
    if (A % 2 == 0 && C % 2 == 0)
    {
        cout << "Both A and C are even" << endl;
    }
    else if (A % 2 != 0 && C % 2 != 0)
    {
        cout << "Both A and C are odd" << endl;
    }
    else
    {
        cout << "A is odd and C is even or vice versa" << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LBCV201E)