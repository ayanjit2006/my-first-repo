# BMCV217 - Rating 267

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T12:08:02.924Z  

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
        int X, N;
        // The variables "points_per_testcase" and "score" were not declared.
        int points_per_testcase, score;
        // The inputs for X and N were not taken.
        cin >> X >> N;
        points_per_testcase = X / 10;
        score = points_per_testcase * N;
        cout << score << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV217)