# BMCV208B

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Abs() - Absolute function

Let us check the $abs$ function in a bit more detail

### Task

There are multiple test cases denoted by the integer $T$.
You are given 2 integers - $A$ and $B$.
For each test case, you need to output the following 4 space separated integers  **on a single line** 

- $A - B$
- $B - A$
- $abs(A - B)$
- $abs(B - A)$

What do you observe in the results?
Go ahead and code out the solution in the IDE.

### Sample 1:
Input
Output

```
3
10 5
5 10
3 11
```

```
5 -5 5 5
-5 5 5 5
-8 8 8 8
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T12:13:57.605Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;

int main() {
    // your code goes here
    int t;
    cin >> t;
    while (t--)
    {
        int A, B;
        cin >> A >> B;
        cout << A - B << " " << B - A << " " << abs(A - B) << " " << abs(B - A) << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV208B)