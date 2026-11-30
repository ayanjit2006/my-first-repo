# LCPPAS69 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Divisible by 3 and 5

Write a program that checks if a given number is divisible by both 3 and 5.

[ **Note:**  Print the output in the same format as given below.]

### Sample 1:
Input
Output

```
15
```

```
Divisible by both 3 and 5
```

### Sample 2:
Input
Output

```
20
```

```
Not divisible by both 3 and 5
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T02:34:15.867Z  

```c_cpp
#include <iostream>

using namespace std;

int main() {
    int num;
    cin >> num;
    if (num % 3 == 0 && num % 5 == 0) {
        cout << "Divisible by both 3 and 5" << endl;
    }
    else {
        cout << "Not divisible by both 3 and 5" << endl;
    }

    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS69)