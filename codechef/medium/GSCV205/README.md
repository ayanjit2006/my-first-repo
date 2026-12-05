# GSCV205

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Input mirror

Now let's write a simple program - the  **Input mirror**. Your program needs to do the following

- Accept an integer input from the console and store it in the variable $N$
- Accept a string input from the console and store it in the variable $S$
- Output the integer and the string on the same line

Solve the problem in the IDE and then click on click on  **Submit**  to proceed.

### Sample 1:
Input
Output

```
5
abcde
```

```
5 abcde
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:56:41.564Z  

```c_cpp
// Solution as follows
#include <bits/stdc++.h>

using namespace std;

int main()
{
    int N;
    string S;
    cin >> N;
    cin >> S;
    cout << N << " " << S;
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/GSCV205)