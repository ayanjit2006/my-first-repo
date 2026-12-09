# FLOW016 - Rating 1000

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### GCD and LCM

Two integers  **A**  and  **B**  are the inputs. Write a program to find GCD and LCM of A and B.

### Input Format

The first line contains an integer  **T**, total number of testcases. Then follow  **T**  lines, each line contains an integer  **A**  and  **B**.

### Output Format

Display the GCD and LCM of  **A**  and  **B**  separated by space respectively. The answer for each test case must be displayed in a new line.

### Constraints

1  **≤**   **T**   **≤**  1000 1  **≤**   **A,B**   **≤**  1000000

### Sample 1:
Input
Output

```
3 
120 140
10213 312
10 30
```

```
20 840
1 3186456
10 30

```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T03:01:08.199Z  

```c_cpp
#include <bits/stdc++.h>
using namespace std;

int gcd(int a, int b) {
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

int main() {
    int t;
    cin>>t;
    while(t--){
        int a,b;
        cin>>a>>b;
        int gcdValue = gcd(a, b);
        long long lcmValue = (long long)a * b / gcdValue;
        
        cout << gcdValue << " " << lcmValue << endl;
    }

}

```

---

[View on CodeChef](https://www.codechef.com/problems/FLOW016)