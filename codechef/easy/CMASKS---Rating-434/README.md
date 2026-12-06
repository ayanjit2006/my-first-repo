# CMASKS - Rating 434

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:21:33.471Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        int x, y, z;
        cin >> x >> y >> z;
        
        if (x > y && x > z) cout << "Setter\n";
        else if (y > x && y > z) cout << "Tester\n";
        else cout << "Editorialist\n";
    }
}
```

---

[View on CodeChef](https://www.codechef.com/problems/CMASKS)