# PRACMCQ6 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Alice Happiness Condition - MCQ

Alice has scored $X$ marks in her test and Bob has scored $Y$ marks in the same test. Alice is happy if she scored at least twice the marks of Bob’s score. Print "Yes" if she is happy.

## Solution

**Language:** C++  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T03:58:19.255Z  

```cpp
#include <iostream>
using namespace std;

int main() {
    int x,y;
    cin>>x>>y;
	if (y>x)
	cout<<"YES";
	else
	cout<<"NO";
	return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/PRACMCQ6)