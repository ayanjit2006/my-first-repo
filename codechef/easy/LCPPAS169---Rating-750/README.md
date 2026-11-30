# LCPPAS169 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T03:50:58.995Z  

```c_cpp
#include <iostream>
using namespace std;
int main() {
    int choice;
    cin >> choice; // use correct operator (>>) with cin 
    switch(choice) { //fix incorrect braces/paranthesis 
        case 1:
            cout << "Option 1 selected";
            break;
        case 2:
            cout << "Option 2 selected";
            break;  // add missing break statement
        case 3:
            cout << "Option 3 selected";
            break;
        default:
            cout << "Invalid choice";
    }

    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS169)