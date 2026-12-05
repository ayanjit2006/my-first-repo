# LCPPAS164 - Rating 850

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** c_cpp  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T02:21:22.538Z  

```c_cpp
#include <iostream>
using namespace std;

int main() {
	int n;
	cin>>n;
	int arr[n];
	int maxi = 0;
	int cnt = 0;
	for(int i = 0; i < n; i++){
	    cin >> arr[i];
	}
	for(int i = 0; i < n; i++){
	    if(arr[i] == 0){
	        cnt = 0;
	    }
	    else{
	        cnt++;
	    }
	    maxi = max(maxi, cnt);
	}
	cout<<maxi<<endl;
}

```

---

[View on CodeChef](https://www.codechef.com/problems/LCPPAS164)