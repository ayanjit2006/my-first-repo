# BUILDINGRACE - Rating 697

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T04:18:46.980Z  

```c_cpp
#include <iostream>

using namespace std;

void solve() {
    int w, x, y, z;
    cin >> w >> x >> y >> z;
    
    // Check individual weights
    if (w == x || w == y || w == z ||
        // Check sum of two weights
        w == (x + y) || w == (y + z) || w == (x + z) ||
        // Check sum of all three weights
        w == (x + y + z)) {
        cout << "YES\n";
    } else {
        cout << "NO\n";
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

[View on CodeChef](https://www.codechef.com/problems/BUILDINGRACE)