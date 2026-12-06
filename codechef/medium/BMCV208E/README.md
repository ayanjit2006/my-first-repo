# BMCV208E

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T12:14:39.031Z  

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
        int N;
        cin >> N;
        int total_games = N / 30;
        int remaining_time = N % 30;
        cout << total_games << " " << remaining_time << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV208E)