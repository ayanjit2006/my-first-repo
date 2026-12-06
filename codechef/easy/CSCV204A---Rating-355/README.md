# CSCV204A - Rating 355

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:17:22.353Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;
int main()
{
    //Note the below commented lines, there is no 't' in this problem
    //int t;
    //cin>>t;
    int X, A, B;
    //Accept 2 integers inputs.
    cin >> X >> A >> B;
    //We need to buy at least 1 kg of apples and 1 kg of oranges 
    if (X >= A + B)
    {
        cout << "Yes" << endl;
    }
    else
    {
        cout << "No" << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/CSCV204A)