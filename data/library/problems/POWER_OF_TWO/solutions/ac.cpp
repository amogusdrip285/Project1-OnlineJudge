#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n;
    cin >> n;
    int k = 0;
    while (n % 2 == 0) n /= 2, k++;
    if (n == 1) cout << k << "\n";
    else cout << "NO\n";
}
