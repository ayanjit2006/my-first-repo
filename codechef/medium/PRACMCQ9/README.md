# PRACMCQ9

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Identify Oneful Pairs - MCQ

Chef defines a pair of positive integers $(a, b)$ to be a $\text{Oneful Pair}$, if

$a + b + (a \cdot b) = 111$

For example, $(1, 55)$ is a $\text{Oneful Pair}$, since $1 + 55 + (1 \cdot 55) = 56 + 55 = 111$.
But $(1, 56)$ is not a $\text{Oneful Pair}$, since $1 + 56 + (1 \cdot 56) = 57 + 56 = 113 \neq 111$.

Which of these pairs are $\text{Oneful Pair}$?

## Solution

**Language:** C++  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T04:12:01.258Z  

```cpp
#include <iostream>
using namespace std;

int main() {
    int x,y;
    cin>>x>>y;
	if(x>= 2*y)
	{
	    cout<<"Yes";
	    
	}
	else
	{
	    cout<<"No";
	}
	cout<<endl;
	return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/PRACMCQ9)