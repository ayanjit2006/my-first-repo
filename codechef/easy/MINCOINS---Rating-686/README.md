# MINCOINS - Rating 686

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T04:13:37.944Z  

```c_cpp
#include <iostream>

using namespace std;

void solve() {
    int x, y;
    cin >> x >> y;
    
    // Total moves = (number of Y-step moves) + (remaining 1-step moves)
    int ans = (x / y) + (x % y);
    cout << ans << "\n";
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

[View on CodeChef](https://www.codechef.com/problems/MINCOINS)