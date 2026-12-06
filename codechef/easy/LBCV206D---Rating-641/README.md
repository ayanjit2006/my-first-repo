# LBCV206D - Rating 641

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Problem (Flip cards) - Solve sub-components

How do we find the minimum number of cards to be flipped?

- One option is to flip $X$ cards
- The other option is to flip $N-X$ cards
- We need to find the minimum of the above

Code out the solution to this sub-problem in the IDE!

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:59:48.217Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;
int main()
{
    int N = 10;
    int X = 4;
    int option1 = X;
    int option2 = N - X;
    cout << min(option1, option2) << endl;

    N = 10;
    X = 6;
    option1 = X;
    option2 = N - X;
    cout << min(option1, option2) << endl;

    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LBCV206D)