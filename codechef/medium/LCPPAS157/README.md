# LCPPAS157

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Prime Check

Given an integer  **N**  less than $10$, determine whether the number  **N**  is prime. If it is prime, print  **prime number** ; otherwise, print  **non-prime number**.

### Sample 1:
Input
Output

```
5
```

```
prime number
```

### Sample 2:
Input
Output

```
2
```

```
prime number
```

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T02:39:33.468Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
	int n;
	cin>>n;
	if(n==2 || n==3 || n==5 || n==7){
	    cout << "prime number\n";
	}
	else{
	    cout << "non-prime number\n";
	}

}

```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS157)