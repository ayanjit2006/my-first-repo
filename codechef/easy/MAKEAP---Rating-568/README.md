# MAKEAP - Rating 568

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-07T13:04:44.818Z  

```c_cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin>>t;
    while(t--){
        int n,x;
        cin>>n>>x;
        int tot = n * x;
        if (tot >= 10000 && tot <= 99999) {  
            cout << "Yes" << endl;
        } else {
            cout << "No" << endl;
        }
    }

}

```

---

[View on CodeChef](https://www.codechef.com/problems/MAKEAP)