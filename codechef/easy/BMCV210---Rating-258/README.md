# BMCV210 - Rating 258

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T11:57:16.442Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;

int main()
{
    int t;
    cin >> t;
    while (t--)
    {
        int X, Y;
        cin >> X;
        //Create a new variable Y for total distance. 5 days a week - Chef will travel 2*X distance each day - i.e. return trip walk to office
        Y = 5 * 2 * X;
        //Output distance traveled for each test case
        cout << Y << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV210)