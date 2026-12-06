# EXPENSES - Rating 679

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T04:24:07.166Z  

```c_cpp
#include <iostream>

using namespace std;

void solve() {
    int x, y, z;
    cin >> x >> y >> z;
    
    // Total time spent playing levels
    int total_time = x * y;
    
    // Number of breaks taken (every 3 levels, excluding a break after the final level)
    int breaks = (x - 1) / 3;
    
    // Add the total break time to the total time
    total_time += breaks * z;
    
    cout << total_time << "\n";
}

int main() {
    // Fast I/O
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int t;
    cin >> t;
    while (t--) {
        solve();
    }
    
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/EXPENSES)