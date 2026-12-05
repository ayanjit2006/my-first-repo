# LCPPAS166 - Rating 850

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Armstrong Number

Write a program to check if the given number $N$ is Armstrong number.

 **Note:**  Armstrong number is a number that is equal to the sum of its own digits each raised to the power of the number of digits.

### Input Format
- The first and only line of input contains a single integer, $N$ - The number that needs to be checked.
### Output Format
- Print on a single line: YES if $N$ is Armstrong number. NO otherwise.
### Constraints
- 0 ≤ $N$ ≤ 1000000
### Sample 1:
Input
Output

```
153
```

```
YES
```

### Explanation:

$1^{\text{3}}$ + $5^{\text{3}}$ + $3^{\text{3}}$ = 1 + 125 + 27 = 153.

The number 153 has 3 digits, so each digit was raised to the power of 3 before summing.

### Sample 2:
Input
Output

```
92727
```

```
YES
```

### Explanation:

$9^{\text{5}}$ + $2^{\text{5}}$ + $7^{\text{5}}$ + $2^{\text{5}}$ + $7^{\text{5}}$ = 59049 + 32 + 16807 + 32 + 16807 = 92727

The number 92727 has 5 digits, so each digit was raised to the power of 5 before summing.

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T03:33:49.962Z  

```c_cpp
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    int N;
    cin >> N;
    
    int original = N;
    int temp = N;
    int digits = 0;
    
    // Count the number of digits
    if (N == 0) {
        digits = 1;
    } else {
        while (temp > 0) {
            digits++;
            temp /= 10;
        }
    }
    
    int sum = 0;
    temp = N;
    
    // Calculate the sum of digits raised to the power of 'digits'
    while (temp > 0) {
        int last_digit = temp % 10;
        sum += round(pow(last_digit, digits)); // round() avoids floating-point precision issues with pow()
        temp /= 10;
    }
    
    // Check if the sum equals the original number
    if (sum == original) {
        cout << "YES" << endl;
    } else {
        cout << "NO" << endl;
    }
    
    return 0;
}
```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS166)