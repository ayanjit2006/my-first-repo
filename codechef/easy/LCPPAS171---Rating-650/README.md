# LCPPAS171 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T02:32:26.022Z  

```c_cpp
#include <iostream>

using namespace std;

int main() {
    string name1, name2;
    cin >> name1 >> name2;
    
    int percent1, percent2;
    cin >> percent1 >> percent2;
    
    if (percent1 > percent2) {
        cout << name1 << "\n";
    }
    else if (percent2 > percent1) {
        cout << name2 << "\n";
    }
    else {
        cout << "equal" << "\n";
    }

}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS171)