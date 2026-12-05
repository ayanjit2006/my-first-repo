# PRACMCQ11

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Dice Sum Good Turn - MCQ

Chef and Chefina are playing with dice. In one turn, both of them roll their dice at once.

They consider a turn to be  *good*  if the  **sum**  of the numbers on their dice is greater than $6$.
Given that in a particular turn Chef and Chefina got $X$ and $Y$ on their respective dice, select the options which are good turns.

## Solution

**Language:** C++  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:13:25.865Z  

```cpp
#include <iostream>
using namespace std;

int main() {
    int T;
    cin>> T;
    for(int i =0;
    i<T; i++){
    int a,b;
    cin >>a>>b;
    cout<<a+b<<endl;
        
    }
	
	return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/PRACMCQ11)