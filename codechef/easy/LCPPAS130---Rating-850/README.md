# LCPPAS130 - Rating 850

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Square of numbers

Write a program that uses a for-each loop to print the square of each element in list of $N$ space separated integers, but skips elements greater than $10$.

Check the sample input and output below for further clarity.

 **Note** : Output the square of each element on a new line.

### Sample 1:
Input
Output

```
5
2 10 12 6 15
```

```
4
100
36
```

### Explanation:

Only 2, 10 and 6 are less or equal than 10, hence their squares are in output.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:05:00.375Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    int values[n];
    for (int i = 0; i < n; ++i) {
        cin >> values[i];
    }

    for (int x : values) {
        if (x > 10) {
            continue;
        }
        cout << x * x << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS130)