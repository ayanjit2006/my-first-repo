# BMCV214 - Rating 339

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Debug this code - Max minus Min

The code given in the IDE is incorrect - Try and debug this program!!!

Given 3 integers - $A$, $B$ and $C$ - you need to find the difference between the highest and the lowest of the given 3 integers.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of $3$ integers $A, B, C$.
### Output Format

For each test case, output on a new line the difference between the highest and the lowest of the given 3 integers.

### Sample 1:
Input
Output

```
2
1 3 10
5 6 7

```

```
9
2

```

### Explanation:

 **Test case $1$:**  Here, $max(1, 3, 10) = 10$ and $min(1, 3, 10) = 1$. Thus, the difference is $9$.

 **Test case $2$:**  Here, $max(5, 6, 7) = 7$ and $min(5, 6, 7) = 5$. Thus, the difference is $2$.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T02:55:26.955Z  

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
        int A, B, C;
        cin >> A >> B >> C;
        //Declare a new variable to store the maximum of the 3 variables.
        int maximum = max(A, max(B, C));
        //Declare a new variable to store the minimum of the 3 variables.  
        int minimum = min(A, min(B, C));
        int D = maximum - minimum;
        // cout command to output 'D' to the console was missing
        cout << D << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV214)