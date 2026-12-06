# LB03B - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Problem 3 (High Accuracy) - Generate examples

Now that we have understood the problem statement, let us write down a few more sample cases or examples.
Review the sample input / output given in the table below.

### Sample 1:
Input
Output

```
6 sample inputs
11
12
13
14
15
16
```

```
6 expected outputs
1
0
2
1
0
2
```

## Solution

**Language:** C++  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:56:42.961Z  

```cpp
//Solution as follows
#include <bits/stdc++.h>

using namespace std;
int main()
{
    int t;
    cin >> t;
    while (t--)
    {
        int X, Y, Z;
        cin >> X >> Y >> Z;
        //Borrow the template from our sub-component
        if ((Z % X == 0) && (Z % Y == 0))
        {
            cout << "ANY" << endl;
        }
        else if (Z % X == 0)
        {
            cout << "CHICKEN" << endl;
        }
        else if (Z % Y == 0)
        {
            cout << "DUCK" << endl;
        }
        else
        {
            cout << "NONE" << endl;
        }
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LB03B)