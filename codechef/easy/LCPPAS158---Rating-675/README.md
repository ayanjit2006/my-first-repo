# LCPPAS158 - Rating 675

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Leap Year

Write a program to check whether a given year is a leap year or not. If a number is divisible by $400$ or divisible by $4$ but not by $100$, then the year is considered a leap year. Print  **Leap year**  if the given year is a leap year; otherwise, print  **Not a leap year**.

### Sample 1:
Input
Output

```
2024
```

```
Leap year
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T02:42:02.731Z  

```c_cpp
#include <iostream>

using namespace std;

int main() {
    int n;
    cin >> n;
    if ((n % 400 == 0) || (n % 4 == 0 && n % 100 != 0)) {
        cout << "Leap year\n";
    }
    else {
        cout << "Not a leap year\n";
    }
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS158)