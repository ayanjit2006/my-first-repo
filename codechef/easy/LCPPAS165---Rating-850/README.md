# LCPPAS165 - Rating 850

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### All Primes in Range

Write a program to print all prime numbers in the range [$L$, $R$].

### Input Format
- The first and only line of input contains two space separated integers, $L$ and $R$ - The start and end of the range.
### Output Format
- Print on a single line, all prime numbers between $L$ and $R$ (inclusive) in increasing order with a space between them.
### Constraints
- 1 ≤ $L$, $R$ ≤ 1000
- $L$ ≤ $R$
### Sample 1:
Input
Output

```
2 11
```

```
2 3 5 7 11
```

### Explanation:

The prime numbers in the range [$2$, $11$] are: $2$, $3$, $5$, $7$ and $11$

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:31:59.439Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int L, R;
    cin >> L >> R;

    // Loop through every number from L to R
    for (int i = L; i <= R; i++) {
        // Numbers less than 2 are not prime
        if (i < 2) {
            continue;
        }

        bool isPrime = true;

        // Check if 'i' is divisible by any number from 2 to i-1
        for (int j = 2; j < i; j++) {
            if (i % j == 0) {
                isPrime = false;
                break; // Not a prime, no need to check further
            }
        }

        // If it is prime, print it
        if (isPrime) {
            cout << i << " ";
        }
    }
    
    cout << endl;
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS165)