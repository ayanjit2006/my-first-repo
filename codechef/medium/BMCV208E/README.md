# BMCV208E

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Practice problem - Absolute function

Chef and Chefina both love chocolates.
Chef's parents gave him $A$ chocolates out of a total of $N$ chocolates.
The remaining chocolates were given to Chefina.
What was the difference between the count of chocolates received by Chef and Chefina?

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case contains 2 space separated integers - $N$ and $A$
### Output Format

For each test case, output on a new line the difference between the count of chocolates received by Chef and Chefina.

### Sample 1:
Input
Output

```
2
100 90
40 10
```

```
80
20
```

### Explanation:

 **Test case 1:**  Chef received 90 Chocolates. Chefina will get 10 chocolates.
Hence the difference of the chocolates received is 80.

 **Test case 2:**  Chef received 10 Chocolates. Chefina will get 30 chocolates.
Hence the difference of the chocolates received is 20.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T12:15:50.073Z  

```c_cpp
//Solution as follows
#include <bits/stdc++.h>

using namespace std;

int main() {
    // your code goes here
    int t;
    cin >> t;
    while (t--)
    {
        int N, A;
        cin >> N >> A;
        int chef_chocolates = A;
        int chefina_chocolates = N - A;
        int diff = abs(chefina_chocolates - chef_chocolates);
        cout << diff << endl;
    }
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/BMCV208E)