# LBCV204A - Rating 628

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Problem (MOVIE2X) - Solve the complete problem

Chef started watching a movie that runs for a total of $X$ minutes.
Chef has decided to watch the first $Y$ minutes ($Y$ is  **even**) of the movie at  **twice**  the usual speed.
How long will Chef spend watching the movie in  **total** ?

- Input format - The first line contains two space separated integers $X, Y$
- Output the total number of minutes that Chef spends in watching the moving
### Sample 1:
Input
Output

```
100 20
```

```
90
```

### Explanation:

For the first $Y = 20$ minutes, Chef watches at twice the usual speed, so the total amount of time spent to watch this portion of the movie is $\frac{Y}{2} = 10$ minutes.

For the remaining $X - Y = 80$ minutes, Chef watches at the usual speed, so it takes him $80$ minutes to watch the remaining portion of the movie.

In total, Chef spends $10 + 80 = 90$ minutes watching the entire movie.

### Sample 2:
Input
Output

```
50 24
```

```
38
```

### Explanation:

For the first $Y = 24$ minutes, Chef watches at twice the usual speed, so the total amount of time spent to watch this portion of the movie is $\frac{Y}{2} = 12$ minutes.

For the remaining $X - Y = 26$ minutes, Chef watches at the usual speed, so it takes him $26$ minutes to watch the remaining portion of the movie.

In total, Chef spends $12 + 26 = 38$ minutes watching the entire movie.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T03:58:34.891Z  

```c_cpp
// Solution as follows
// Remember - there is no t in this problem
#include <bits/stdc++.h>

using namespace std;
int main()
{
    int X, Y;
    cin >> X >> Y;
    //declare a variable watchtime to store the solution
    int watchtime = (X - Y) + (Y / 2);
    cout << watchtime << endl;
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LBCV204A)