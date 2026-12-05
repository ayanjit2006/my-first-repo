# LCPPAS139 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Calculate power

Write a function named  **calculatePower**  that takes two integer,  **base**  and  **exponent**  respectively, and returns the result of raising  **base**  to the power of  **exponent**.

### Sample 1:
Input
Output

```
2 3
```

```
8
```

### Explanation:

23 = 8

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:26:40.072Z  

```c_cpp
#include <iostream>
using namespace std;

int calculatePower(int base, int exponent) {
    int result = 1;
    for(int i = 0; i < exponent; i++) {
       result *= base;
    }
    return result;
}

int main() {
    int base, exponent;
    cin >> base >> exponent;
    int result = calculatePower(base, exponent);
    cout << result;
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS139)