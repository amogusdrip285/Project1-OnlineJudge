#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, k;
    cin >> n >> k;
    ll buses = (n + k - 1) / k;
    cout << buses << " " << buses * k - n << "\n";
}
