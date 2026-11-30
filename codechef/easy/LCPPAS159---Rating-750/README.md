# LCPPAS159 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Multiplication and Addition

Write a program to input the length and all the elements of an array, then calculate and print the  **sum**  and  **product**  of its elements.

### Sample 1:
Input
Output

```
3
2 3 4
```

```
9 24
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T13:27:32.774Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
	int n;
	cin>>n;
	int arr[n];
	for(int i = 0; i < n; i++){
	    cin >> arr[i];
	}
	int sum = 0;
	int product = 1;
	for(int i = 0; i < n; i++){
	    sum += arr[i];
	    product *= arr[i];
	}
	cout<< sum << " " << product <<"\n";

}

```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS159)