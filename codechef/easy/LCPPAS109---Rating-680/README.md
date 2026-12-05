# LCPPAS109 - Rating 680

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Print Squares

Write a program that utilizes a while loop to print the squares of numbers from 1 to $N$.

Check the sample input / output below further clarity.

### Sample 1:
Input
Output

```
5
```

```
1 4 9 16 25
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T02:03:53.198Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int num = 1;
    int max;
    cin >> max;
    while (num <= max){
       cout << num * num << " ";
       num++;
    }
    return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS109)