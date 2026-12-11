#include <bits/stdc++.h>
using namespace std;

int main() {
    int a;
    int total = 0;
    cin >> a;

    if(a/100 == 1){
        total++;
    } if((a%100)/10 == 1){
        total++;
    } if(a%10 == 1){
        total++;
    }
    cout << total << "\n";
return 0;
}