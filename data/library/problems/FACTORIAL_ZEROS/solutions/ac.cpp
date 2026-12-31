#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, zeros = 0;
    cin >> n;
    while (n /= 5) zeros += n;
    cout << zeros << "\n";
}
