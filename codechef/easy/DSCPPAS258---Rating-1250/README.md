# DSCPPAS258 - Rating 1250

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Pointer Arithmetic

What will be the output of the given code snippet:

```
#include <iostream>
using namespace std;

int main() {
    int arr[] = {1, 2, 3, 4, 5};
    int *ptr = arr;
    cout<<*(ptr++)<<endl;
    cout<<*(ptr + 2)<<endl;
    cout<<*(++ptr)<<endl;
    cout<<*(ptr--);
    return 0;
}

```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:35:28.612Z  

```c_cpp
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

[View on CodeChef](https://www.codechef.com/problems/DSCPPAS258)