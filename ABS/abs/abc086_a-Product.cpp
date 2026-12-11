#include <bits/stdc++.h>
using namespace std;

int main() {
    int a, b, c;
    cin >> a >> b;

    c = a*b;
    if(c%2 == 0){
        cout << "Even\n";
    } else{
        cout << "Odd\n";
    }
    return 0;
}