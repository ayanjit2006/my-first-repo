# CANDYDIST - Rating 660

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T04:02:17.921Z  

```c_cpp
#include <iostream>

using namespace std;

void solve() {
    int sx, sy, ex, ey;
    cin >> sx >> sy >> ex >> ey;
    
    // If they lie on the same row or same column, it takes 2 moves.
    // Otherwise, it takes 1 move.
    if (sx == ex || sy == ey) {
        cout << 2 << "\n";
    } else {
        cout << 1 << "\n";
    }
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

[View on CodeChef](https://www.codechef.com/problems/CANDYDIST)