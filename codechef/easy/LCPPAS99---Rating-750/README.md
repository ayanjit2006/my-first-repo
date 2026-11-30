# LCPPAS99 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Multiply elements

Write a program to declare and accept an array / list of $N$ space separate integers.
Calculate the  **multiplication**  of the 1st and 3rd elements of the array and output the same to the console.

Check the sample input / output below for further clarity.

### Sample 1:
Input
Output

```
5
10 12 25 9 20
```

```
250
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T13:24:37.529Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
    int N;
    cin >> N;

    int arr[N];
    for (int i = 0; i < N; ++i) {
        cin >> arr[i];
    }
    
    int result = arr[0] * arr[2];
    cout << result << endl;

    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS99)