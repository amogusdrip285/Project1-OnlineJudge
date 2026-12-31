#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, reversed = 0;
    cin >> n;
    for (; n != 0; n /= 10) reversed = reversed * 10 + n % 10;
    cout << reversed << "\n";
}
