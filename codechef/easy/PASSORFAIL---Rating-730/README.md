# PASSORFAIL - Rating 730

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T04:19:55.855Z  

```c_cpp
#include <iostream>

using namespace std;

void solve() {
    float A, B, X, Y;
    cin >> A >> B >> X >> Y;
    
    // Calculate time taken for both
    float timeChef = A / X;
    float timeChefina = B / Y;
    
    if (timeChef < timeChefina) {
        cout << "Chef\n";
    } else if (timeChefina < timeChef) {
        cout << "Chefina\n";
    } else {
        cout << "Both\n";
    }
}

int main() {
    int T;
    cin >> T;
    while (T--) {
        solve();
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/PASSORFAIL)