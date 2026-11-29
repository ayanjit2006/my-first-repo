# LCPPAS59 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Positive and Negative

Write a program to check whether the given number as input is positive, negative, or zero.

### Sample 1:
Input
Output

```
20  
```

```
Positive  
```

### Sample 2:
Input
Output

```
0
```

```
Zero
```

### Sample 3:
Input
Output

```
-95
```

```
Negative
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T02:16:12.984Z  

```c_cpp
#include <iostream>
using namespace std;

int main() 
{
    int num;
    cin >> num;
    if(num < 0)
    {
        cout << "Negative" <<endl;
    }
    else if(num > 0) 
    {
        cout << "Positive" << endl;
    }
    else 
    {
        cout << "Zero" << endl;
    }

    return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS59)