# LCPPAS130 - Rating 760

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:04:44.852Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    int numbers[n];
    for (int i = 0; i < n; ++i) {
        cin >> numbers[i];
    }
    
    for (int i = 0; i < n; i++) {
        if (numbers[i] == 8) {
           cout << i;            
           break;
        }
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS130)