# SCALENE - Rating 429

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-07T12:54:07.352Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int t;
    cin >> t;
    
    while (t--) {
        int x, y;
        cin >> x >> y;
        cout << y + max(0, y - x) << endl;
    }
    
    return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/SCALENE)