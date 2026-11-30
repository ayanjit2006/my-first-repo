# LCPPAS80 - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Arithmetic operation

Write a C++ program that takes two integers and an operator (+, -, *, /) as input.
Use a 'switch' statement to perform the corresponding arithmetic operation and print the result.

Check the sample input / output below for clarity.

(**Note:**  It is guaranteed that in the hidden test cases, the second number will not be 0 during division.)

### Sample 1:
Input
Output

```
5 2 +
```

```
7
```

### Sample 2:
Input
Output

```
10 10 /
```

```
1
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T03:25:07.153Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
  int num1, num2;
  char op;
  cin >> num1 >> num2;
  cin >> op; 

  switch(op) {
    case '+': 
      cout << num1 + num2; 
      break;
    case '-': 
      cout << num1 - num2; 
      break;
    case '*': 
      cout << num1 * num2; 
      break;
    case '/': 
      cout << num1 / num2; 
      break;
    default: 
      cout << "Invalid operator";
  }

  return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS80)