# LBCV202D - Rating 591

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Problem(Farm animals) - Solve sub-components

How do we find the following?

- $Z$ is divisible only by $X$
- $Z$ is divisible only by $Y$
- $Z$ is divisible by both $X$ and $Y$
- $Z$ is divisible by neither $X$ nor $Y$

Code it out in the IDE and click on  **Submit**  to continue.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:55:44.384Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;
int main()
{
    int X = 3;
    int Y = 4;
    int Z = 12;
    if ((Z % X == 0) && (Z % Y == 0))
    {
        cout << "Z is divisible by both X and Y" << endl;
    }
    else if (Z % X == 0)
    {
        cout << "Z is divisible only by X" << endl;
    }
    else if (Z % Y == 0)
    {
        cout << "Z is divisible only by Y" << endl;
    }
    else
    {
        cout << "Z is divisible by neither X nor Y" << endl;
    }
    X = 3;
    Y = 5;
    Z = 13;
    if ((Z % X == 0) and(Z % Y == 0))
    {
        cout << "Z is divisible by both X and Y" << endl;
    }
    else if (Z % X == 0)
    {
        cout << "Z is divisible only by X" << endl;
    }
    else if (Z % Y == 0)
    {
        cout << "Z is divisible only by Y" << endl;
    }
    else
    {
        cout << "Z is divisible by neither X nor Y" << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LBCV202D)