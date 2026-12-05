# LCPPAS165 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:30:12.689Z  

```c_cpp
#include <iostream>
using namespace std;

int calculateArea(int length, int width) {
    return length * width;
}

int main() {
    int length, width;
    cin >> length >> width;
    int area = calculateArea(length, width);
    cout << area;
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS165)