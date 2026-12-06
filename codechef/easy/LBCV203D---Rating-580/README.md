# LBCV203D - Rating 580

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Problem 3 (High Accuracy) - Solve sub-components

How do we find the number of questions incorrectly solved?

- If $X$ is divisible by 3, then minimum number of questions incorrect is $0$
- If $X+1$ is divisible by 3, then minimum number of questions incorrect is $1$
- If $X+2$ is divisible by 3, then minimum number of questions incorrect is $2$

Go ahead and code out this sub-problem in the IDE!

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:57:01.792Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;
int main()
{
    int X = 30;
    if (X % 3 == 0)
    {
        cout << "Number of questions incorrctly solved is 0" << endl;
    }
    else if ((X + 1) % 3 == 0)
    {
        cout << "Number of questions incorrctly solved is 1" << endl;
    }
    else
    {
        cout << "Number of questions incorrctly solved is 2" << endl;
    }
    X = 34;
    if (X % 3 == 0)
    {
        cout << "Number of questions incorrctly solved is 0" << endl;
    }
    else if ((X + 1) % 3 == 0)
    {
        cout << "Number of questions incorrctly solved is 1" << endl;
    }
    else
    {
        cout << "Number of questions incorrctly solved is 2" << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LBCV203D)