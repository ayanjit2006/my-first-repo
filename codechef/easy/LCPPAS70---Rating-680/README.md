# LCPPAS70 - Rating 680

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Increase or Decrease

Write a program that takes three space separated numbers as input.

- Prints "Increasing" if the numbers are in strictly increasing order,
- "Decreasing" if they are in strictly decreasing order,
- and "Neither" otherwise.

Check the sample input / output below for further clarity.

### Sample 1:
Input
Output

```
20 30 41
```

```
Increasing
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T02:35:05.712Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
  int a, b, c;
  cin >> a >> b >> c;

  if (a < b && b < c) {
    cout << "Increasing";
  } else if (a > b && b > c) {
    cout << "Decreasing";
  } else {
    cout << "Neither";
  }

  return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS70)