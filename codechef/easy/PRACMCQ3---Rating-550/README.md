# PRACMCQ3 - Rating 550

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Calculate Theater Parking Fees - MCQ

Chef needs to park her car while she watches a movie. The parking charges at the theater are as follows:

- Rs. $X$ for the first 1 hour
- Rs. $Y$ for every extra hour after the first hour

If Chef parks her car for $H$ hours, what is the total parking charges that she should pay?

## Solution

**Language:** C++  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T02:01:24.401Z  

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
	int R, C, E;
	cin >> R >> C >> E;
	
    int total_cells = (R + E) * C; // Calculate the total number of cells
    
    cout << total_cells; // Output the result

    return 0;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/PRACMCQ3)