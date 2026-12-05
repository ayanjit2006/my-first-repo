# PRACMCQ13

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Calculate Total Squats - MCQ

Somu went to the gym today. He decided to do $X$ sets of squats. Each set consists of $15$ squats. What is the total number of squats that he did today?

## Solution

**Language:** C++  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:21:31.475Z  

```cpp
#include <iostream>

using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        int x, y, a;
        cin >> x >> y >> a;
        
        // Ternary operator: condition ? if_true : if_false
        cout << (a >= x && a < y ? "YES\n" : "NO\n");
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/PRACMCQ13)