# LCPPAS110 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Print factorial

Write a program that uses a do-while loop to find the factorial of a given number.

### Sample 1:
Input
Output

```
5
```

```
120
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T02:04:47.317Z  

```c_cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
	int n;
	cin >> n;

	long long fact = 1;
	int i = 1;

	do {
		fact *= i;
		i++;
	} while (i <= n);

	cout << fact << "\n";
	return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS110)