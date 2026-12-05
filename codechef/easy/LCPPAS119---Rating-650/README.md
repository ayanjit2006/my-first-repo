# LCPPAS119 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Sum of numbers

Write a program using a for loop to calculate the sum of the first $N$ natural numbers.

Check the sample input / output below for further details.

### Input Format
- The first and only line of input contain a positive integer $N$.
### Output Format
- Output on a single line, the sum of first $N$ natural numbers.
### Sample 1:
Input
Output

```
10
```

```
55
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T02:13:17.201Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    int sum = 0;
    for (int i = 1; i <= n; ++i) {
        sum += i;
    }
    cout << sum;

    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS119)