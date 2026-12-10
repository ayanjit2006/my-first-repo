# JASSIGNMENTS - Rating 504

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-10T04:10:33.347Z  

```c_cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin >> t;
    while(t--) {
        int n, x;
        cin >> n >> x;
        // Calculate the number of subscriptions needed (rounding up) and multiply by cost x
        int subscriptions = (n + 5) / 6;
        cout << subscriptions * x << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/JASSIGNMENTS)