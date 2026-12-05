# DSCPPAS257 - Rating 1420

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Modification using Pointers

Consider the following C++ function:

```
#include <iostream>
using namespace std;

int main() {
    int value1 = 5, value2 = 10;
    int *p1 = &value1,* p2 = &value2;
    int **dp1 = &p1,** dp2 = &p2;
    cout << "Before modification:" << endl;
    cout << "value1: " << value1 << ", value2: " << value2 << endl;
     *dp1 =* dp2;
    **dp2 = 20;
    cout << "After modification:" << endl;
    cout << "value1: " << value1 << ", value2: " << value2 << endl;
    cout << "p1 points to: " << *p1 << endl;
    cout << "p2 points to: " << *p2 << endl;
}

```

What will be the output?

## Solution

**Language:** default  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:35:48.623Z  

```default
#include <iostream>
using namespace std;

// Function to double the value of an integer using a pointer
void doubleValue(int* p) {
    *p *= 2;
}

int main() {
    // Define an integer variable and take input
    int x;
    
    cin >> x;
   

    // Create a pointer to the integer variable
    int* ptr = &x;

    
    // Call the function to double the value of the integer using the pointer
    doubleValue(ptr);

    // Print the final value of the integer
    cout << x << endl;

    return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/DSCPPAS257)