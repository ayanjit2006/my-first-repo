# LCPPAS140 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Calculate area

Develop a function to compute and return the area of a rectangle, given its length and width.

### Sample 1:
Input
Output

```
5 8
```

```
40
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:29:58.211Z  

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

[View on CodeChef](https://www.codechef.com/problems/LCPPAS140)