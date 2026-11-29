# LCPPAS156 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Prodigy Student

Write a program to input two student's names and percentages and print the name of the student with the higher percentage. In case they score equal percentages, print ' **equal** '.

### Input Format
- The first line of input will contain two strings: the name of the first student and the name of the second student.
- The second line of input will contain two percentages: the percentage of the first student and the percentage of the second student.
### Sample 1:
Input
Output

```
Amit Swarup
95 92
```

```
Amit
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T02:29:32.720Z  

```c_cpp
#include <iostream>

using namespace std;

int main() {
    string name1, name2;
    cin >> name1 >> name2;
    
    int percent1, percent2;
    cin >> percent1 >> percent2;
    
    if (percent1 > percent2) {
        cout << name1 << "\n";
    }
    else if (percent2 > percent1) {
        cout << name2 << "\n";
    }
    else {
        cout << "equal" << "\n";
    }

}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS156)