# FAVOURITENUM - Rating 420

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-07T12:58:21.276Z  

```c_cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
	int t;
	cin>>t;
	while(t--)
	{
	    int n;
	    cin>>n;
	    int sum=0;
	    while(n!=0)
	    {
	        int d=n%10;
	        sum=sum+d;
	        n=n/10;
	    }
	    cout<<sum<<"\n";
	}
}

```

---

[View on CodeChef](https://www.codechef.com/problems/FAVOURITENUM)