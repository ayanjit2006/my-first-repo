# SUGARCANE - Rating 562

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-13T02:37:20.571Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    // Fast I/O
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int t;
    cin >> t;
    while(t--) {
        long long A, B, X, Y;
        cin >> A >> B >> X >> Y;
        
        // Check if available power >= required power
        if (X * Y >= A * B) {
            cout << "Yes\n";
        } else {
            cout << "No\n";
        }
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/SUGARCANE)