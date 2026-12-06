# WGHTS - Rating 711

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T04:18:04.932Z  

```c_cpp
#include <bits/stdc++.h>
using namespace std;

void solve() {
    int x;
    cin >> x;
    
    // If X is not divisible by 5, it's impossible
    if (x % 5 != 0) {
        cout << -1 << "\n";
    } 
    // If X is divisible by 10
    else if (x % 10 == 0) {
        cout << x / 10 << "\n";
    } 
    // If X is divisible by 5 but not by 10
    else {
        cout << (x / 10) + 1 << "\n";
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

[View on CodeChef](https://www.codechef.com/problems/WGHTS)