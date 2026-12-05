# LCPPAS166 - Rating 850

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:32:10.745Z  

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

[View on CodeChef](https://www.codechef.com/problems/LCPPAS166)