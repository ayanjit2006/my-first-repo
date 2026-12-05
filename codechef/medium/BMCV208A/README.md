# BMCV208A

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Some useful math functions

Below are some simple math formulae that you will find useful

- $min(A, B)$ - Returns the smallest among $2$ integers $A$ and $B$
- $max(A, B)$ - Returns the largest among $2$ integers $A$ and $B$
- $abs(A - B)$ - Necessarily returns the absolute value of $(A - B)$
- $A$ % $B$ - Returns the remainder when $A$ is divided by $B$

Proceed to the IDE to test out the syntax.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T12:11:49.907Z  

```c_cpp
// Click on 'Submit' to check the output of the functions
// Click on 'Next' to proceed
#include <bits/stdc++.h>

using namespace std;

int main()
{
    int A = 30;
    int B = 45;
    int C = 36;

    //Output the maximum value of A, B
    cout << max(A, B) << endl;

    //Output the minimum value of A, B
    cout << min(A, B) << endl;

    //Output the absolute value of the difference of A and C
    cout << abs(A - C) << endl;

    //Output the absolute value of the difference of C and A
    cout << abs(C - A) << endl;

    int D = 6;
    int E = 9;
    //Output the remainder when A is divided by D and E
    cout << A % D << endl;
    cout << A % E << endl;

    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV208A)