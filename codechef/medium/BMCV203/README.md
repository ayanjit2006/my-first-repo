# BMCV203

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T12:00:05.849Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;

int main()
{
    int t;
    cin >> t;
    while (t--)
    {
        int A, B, D, Q;
        //Accept 2 integers as inputs
        cin >> A >> B;
        //Difference of inputs
        D = A - B;
        //Division of inputs. 
        Q = A / B;
        //Print the desired output for each test case
        cout << D << " " << Q << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV203)